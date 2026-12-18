#!/usr/bin/env python3
"""Validate repository structure, manifests, skills and documentation. Exit code 1 on any error.

Manifest rules come from the Claude Code docs (plugin manifest reference, marketplace reference) and the
the open Agent Skills specification. The official `claude plugin validate` is NOT run here (it needs
the Claude Code CLI); run it yourself before publishing: claude plugin validate .
"""
import hashlib, json, pathlib, re, subprocess, sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
errors, warnings = [], []
err = lambda m: errors.append(m); warn = lambda m: warnings.append(m)
rel = lambda p: str(p.relative_to(ROOT))
try: import yaml
except ImportError: yaml = None

core = sorted(p.parent for p in ROOT.glob("skills/*/SKILL.md"))
md_files = sorted(p for p in ROOT.rglob("*.md") if ".git" not in p.parts and "node_modules" not in p.parts)

def frontmatter(path):
    m = re.match(r"^---\n(.*?)\n---\n", path.read_text(), re.S)
    if not m: return None
    return yaml.safe_load(m.group(1)) if yaml else dict(re.findall(r"^(\w[\w-]*):\s*(.*)$", m.group(1), re.M))

# ---- 1. skills (Agent Skills spec + this repo's rules)
def check_skill(d, strict):
    fm = frontmatter(d / "SKILL.md"); report = err if strict else warn
    if fm is None: err(f"{rel(d)}/SKILL.md: missing YAML frontmatter"); return
    name, desc = str(fm.get("name", "")), str(fm.get("description", ""))
    if name != d.name: err(f"{rel(d)}: name '{name}' must match the directory name")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64: report(f"{rel(d)}: name must be lowercase hyphen-case, at most 64 chars")
    if not desc.strip(): report(f"{rel(d)}: empty description")
    if len(desc) > 1024: report(f"{rel(d)}: description is {len(desc)} chars (spec maximum 1024)")
    if strict:
        if "<" in desc or ">" in desc: err(f"{rel(d)}: description contains angle brackets")
        n = (d / "SKILL.md").read_text().count("\n")
        if n > 500: err(f"{rel(d)}/SKILL.md: {n} lines (keep under 500)")
for d in core: check_skill(d, True)
print(f"ok  {len(core)} core skills checked")

# ---- 2. markdown hygiene (own files only)
for f in md_files:
    t = f.read_text()
    if t.count("```") % 2: err(f"{rel(f)}: unbalanced code fences")
    if len([l for l in t.splitlines() if l.strip()]) < 3: err(f"{rel(f)}: nearly empty file")
for f in ROOT.rglob("*"):
    if f.is_file() and ".git" not in f.parts and "node_modules" not in f.parts and f.stat().st_size == 0:
        err(f"{rel(f)}: empty file")

# ---- 3. internal references
EXT = r"(?:md|json|py|mjs|sh|skill|html)"
def resolves(ref, base, skill):
    c = [base / ref, ROOT / ref, ROOT / "scripts" / ref, ROOT / "tests" / ref]
    if skill: c += [skill / ref, skill / "references" / ref, skill / "examples" / ref]
    c += list((ROOT / "skills").glob(f"*/references/{ref}")) + list((ROOT / "skills").glob(f"*/examples/{ref}"))
    return any(x.exists() for x in c)
for f in md_files:
    t = re.sub(r"```.*?```", "", f.read_text(), flags=re.S)
    skill = next((d for d in core if d in f.parents or d == f.parent), None)
    refs = set(re.findall(r"`([\w./-]+\.%s)`" % EXT, t)) | set(re.findall(r"\]\(([\w./-]+\.%s|[\w./-]+/)\)" % EXT, t))
    for r in refs:
        if r.startswith(("http", "~", "/", ".")) or "*" in r or r in ("SKILL.md", "CLAUDE.md", "data.json", "index.html", "orders.csv"): continue
        ok = resolves(r, f.parent, skill) if not r.endswith("/") else ((f.parent / r).exists() or (ROOT / r).exists())
        if not ok: err(f"{rel(f)}: broken reference `{r}`")

# ---- 4. JSON files and manifests (schemas from the Claude Code docs)
for j in ROOT.rglob("*.json"):
    if ".git" in j.parts or "node_modules" in j.parts: continue
    try: json.loads(j.read_text())
    except Exception as e: err(f"{rel(j)}: invalid JSON ({e})")
RESERVED = {"claude-code-marketplace","claude-code-plugins","claude-plugins-official","anthropic-marketplace","anthropic-plugins","agent-skills","anthropic-agent-skills","life-sciences","knowledge-work-plugins","claude-for-legal","claude-for-financial-services","financial-services-plugins","first-party-plugins","claude-tag-plugins","claude-community","claude-plugins-community","healthcare","anthropic-plugin-directory","claude-plugin-directory","inline","builtin","skills-dir","synced","claude-plugin-test"}
ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
PLUGIN_KEYS = {"name","displayName","version","description","author","homepage","repository","license","keywords","commands","agents","skills","hooks","outputStyles","themes","mcpServers","lspServers","userConfig","channels","dependencies","engines","defaultEnabled","experimental","$schema"}
MKT_KEYS = {"name","owner","plugins","$schema","description","version","metadata","forceRemoveDeletedPlugins","allowCrossMarketplaceDependenciesOn","renames"}
ENTRY_KEYS = PLUGIN_KEYS | {"source","category","tags","strict","relevance","metadata","headers","headersHelper"}

def check_plugin_json(path):
    pj = json.loads(path.read_text()); base = path.parent.parent
    if not pj.get("name") or not ID.fullmatch(pj["name"]): err(f"{rel(path)}: 'name' is required and must use letters, digits, . _ -")
    if str(pj.get("name", "")).startswith(("claude-", "anthropic-")): err(f"{rel(path)}: names starting with claude- or anthropic- are not allowed for third-party plugins")
    for k in pj:
        if k not in PLUGIN_KEYS: warn(f"{rel(path)}: unknown key '{k}' (Claude Code ignores it)")
    if not (base / "skills").is_dir(): err(f"{rel(path)}: plugin has no skills/ directory at {rel(base) or '.'}")
    return pj
pj_core = check_plugin_json(ROOT / ".claude-plugin/plugin.json")
mk = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
if not ID.fullmatch(mk.get("name", "")) or ".." in mk.get("name", ""): err("marketplace: invalid name")
if mk.get("name") in RESERVED or mk.get("name", "").startswith("claudeai-"): err("marketplace: reserved name")
if not mk.get("owner", {}).get("name"): err("marketplace: owner.name is required")
if not mk.get("description"): warn("marketplace: no description")
for k in mk:
    if k not in MKT_KEYS: warn(f"marketplace: unknown top-level key '{k}'")
names = set()
for i, e in enumerate(mk.get("plugins", [])):
    n = e.get("name", "")
    if not ID.fullmatch(n): err(f"marketplace plugins[{i}]: invalid name '{n}'")
    if n in names: err(f"marketplace: duplicate plugin name '{n}'")
    names.add(n)
    src = e.get("source")
    if not isinstance(src, str): err(f"marketplace plugins[{i}]: this repo uses relative-path sources"); continue
    if src != "." and not src.startswith("./"): err(f"marketplace plugins[{i}]: relative source must start with ./ (got {src})")
    if ".." in src or "\\" in src: err(f"marketplace plugins[{i}]: source must not contain .. or backslashes")
    target = (ROOT / src).resolve()
    if not (target / ".claude-plugin/plugin.json").exists(): err(f"marketplace plugins[{i}]: {src} has no .claude-plugin/plugin.json")
    for k in e:
        if k not in ENTRY_KEYS: warn(f"marketplace plugins[{i}]: unknown key '{k}'")
if len(names) < 1: err("marketplace has no plugins")
core_names = {d.name for d in core}
listed = next((e.get("description", "") for e in mk["plugins"] if e["name"] == pj_core["name"]), "")
for n in core_names:
    if n not in listed: warn(f"marketplace entry description does not mention skill '{n}'")
print("ok  plugin and marketplace manifests checked against the documented schema")

# ---- 6. single sources of truth
defs = [f for f in md_files if "enum Motion {" in f.read_text()]
if len(defs) != 1: err(f"expected exactly one 'enum Motion' definition, found {len(defs)}")
else:
    motion = defs[0].read_text()
    swift = {k: float(v) for k, v in re.findall(r"static let (micro|standard|emphasized|wordStep|maxStaggerSpread)\s*=\s*([\d.]+)", motion)}
    want = {"--dur-micro": swift.get("micro"), "--dur-standard": swift.get("standard"), "--dur-emphasized": swift.get("emphasized"), "--stagger": swift.get("wordStep"), "--stagger-max": swift.get("maxStaggerSpread")}
    for f in [ROOT / "skills/dashboard-design/references/dashboard-animations.md", ROOT / "examples/dashboard/index.html"]:
        css = f.read_text()
        for var, val in want.items():
            m = re.search(re.escape(var) + r"\s*:\s*(\d*\.?\d+)s", css)
            if not m: err(f"{rel(f)}: motion token {var} not found")
            elif abs(float(m.group(1)) - val) > 1e-9: err(f"{rel(f)}: {var} = {m.group(1)}s but animation-system.md says {val}")
    for f in md_files:
        if f not in defs and re.search(r"static let (instant|micro|standard|emphasized|maxStaggerSpread)\s*=", f.read_text()): err(f"{rel(f)}: redefines motion tokens")
if subprocess.run([sys.executable, str(ROOT / "scripts/sync_rules.py"), "--check"], capture_output=True).returncode: err("ten rules are out of sync (run: python3 scripts/sync_rules.py)")
if subprocess.run([sys.executable, str(ROOT / "scripts/package_skills.py"), "--check"], capture_output=True).returncode: err("dist/ is stale (run: python3 scripts/package_skills.py)")
imp = re.search(r"^@(\S+)", (ROOT / ".claude/CLAUDE.md").read_text(), re.M)
if not imp or not ((ROOT / ".claude") / imp.group(1)).resolve().exists(): err(".claude/CLAUDE.md: @import target does not exist")
print("ok  motion tokens, ten rules, dist/ and CLAUDE.md import are consistent")

# ---- 7. docs mention every skill; no long duplicated paragraphs
for doc in ("README.md", "AGENTS.md"):
    t = (ROOT / doc).read_text()
    for n in core_names:
        if n not in t: err(f"{doc} does not mention skill '{n}'")
if not (ROOT / "scripts/install.sh").read_text().startswith("#!"): err("scripts/install.sh is missing its shebang line")
seen = defaultdict(set)
for f in md_files:
    in_code = False
    for line in f.read_text().splitlines():
        if line.startswith("```"): in_code = not in_code
        s = line.strip()
        if not in_code and len(s) >= 140: seen[s].add(rel(f))
for s, fs in seen.items():
    if len(fs) > 1: warn(f"duplicated text in {sorted(fs)}: {s[:70]}...")

for w in warnings: print("WARN", w)
for e in errors: print("ERROR", e)
print(f"\n{len(md_files)} markdown files, {len(core)} core skills, {len(errors)} error(s), {len(warnings)} warning(s)")
sys.exit(1 if errors else 0)
