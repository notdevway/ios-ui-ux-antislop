#!/usr/bin/env python3
"""Build dist/<skill>.skill archives from skills/<skill>/ (a .skill file is a zip with one top-level folder).

Reproducible (fixed timestamps, sorted entries) and independent of any vendor tooling.
Usage: python3 scripts/package_skills.py            # write dist/
       python3 scripts/package_skills.py --check    # exit 1 if dist/ is stale
"""
import hashlib, pathlib, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
EPOCH = (2026, 1, 1, 0, 0, 0)

def files(skill_dir):
    return sorted(p for p in skill_dir.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.suffix != ".pyc")

def digest_tree(skill_dir):
    return {f"{skill_dir.name}/{p.relative_to(skill_dir).as_posix()}": hashlib.sha256(p.read_bytes()).hexdigest() for p in files(skill_dir)}

def digest_zip(path):
    with zipfile.ZipFile(path) as z:
        return {i.filename: hashlib.sha256(z.read(i)).hexdigest() for i in z.infolist() if not i.is_dir()}

def build(skill_dir):
    out = DIST / f"{skill_dir.name}.skill"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for p in files(skill_dir):
            info = zipfile.ZipInfo(f"{skill_dir.name}/{p.relative_to(skill_dir).as_posix()}", EPOCH)
            info.external_attr = 0o644 << 16; info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, p.read_bytes())
    return out

skills = sorted(d for d in (ROOT / "skills").iterdir() if (d / "SKILL.md").exists())
if "--check" in sys.argv:
    stale = [d.name for d in skills if not (DIST / f"{d.name}.skill").exists() or digest_zip(DIST / f"{d.name}.skill") != digest_tree(d)]
    extra = [p.name for p in DIST.glob("*.skill") if p.stem not in {d.name for d in skills}] if DIST.exists() else []
    for n in stale: print("STALE dist/" + n + ".skill")
    for n in extra: print("EXTRA dist/" + n)
    sys.exit(1 if stale or extra else 0)
DIST.mkdir(exist_ok=True)
for old in DIST.glob("*.skill"): old.unlink()
for d in skills: print("built", build(d).relative_to(ROOT))
