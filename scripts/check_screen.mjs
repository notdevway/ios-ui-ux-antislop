#!/usr/bin/env node
// Real-browser checker for the standing UI rules on web pages.
// Usage: node scripts/check_screen.mjs <url-or-file> [<url-or-file> ...] [--reduced-motion] [--light-only] [--wait=1200] [--click="#a,#b"]
// --click: selectors clicked in order before auditing (open menus, panels, tabs so hidden UI is checked too).
// Measures: horizontal overflow, tap targets (rule 1), text and field sizes (rule 2), contrast (rule 6),
// long ungrouped lists (rule 5), clipped text. Everything else (rules 3,4,7-10) needs human or model judgement.
// Requires Playwright (npm i -D playwright, then: npx playwright install chromium).
import { createRequire } from "node:module";
import { resolve } from "node:path";
import { pathToFileURL } from "node:url";
const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require("playwright")); }
catch { console.error("Playwright not found. Install it (npm i -D playwright; npx playwright install chromium) and retry."); process.exit(2); }

const argv = process.argv.slice(2);
const flags = Object.fromEntries(argv.filter((a) => a.startsWith("--")).map((a) => { const [k, v] = a.slice(2).split("="); return [k, v ?? true]; }));
const targets = argv.filter((a) => !a.startsWith("--")).map((a) => (/^https?:|^file:/.test(a) ? a : pathToFileURL(resolve(a)).href));
if (!targets.length) { console.error("usage: check_screen.mjs <url-or-file> ... [--reduced-motion] [--light-only] [--wait=ms]"); process.exit(2); }
const VIEWPORTS = [["desktop", 1440, 900], ["tablet", 820, 1180], ["phone", 390, 844]];
const SCHEMES = flags["light-only"] ? ["light"] : ["light", "dark"];

function audit() {  // runs inside the page
  const MIN_TAP = 44, BODY_MIN = 16, META_MIN = 13, out = { fail: [], warn: [], info: [] };
  const sel = (el) => { const p = []; for (let e = el; e && e.nodeType === 1 && p.length < 4; e = e.parentElement) p.unshift(e.tagName.toLowerCase() + (e.id ? "#" + e.id : e.classList[0] ? "." + e.classList[0] : "")); return p.join(" > "); };
  const hiddenByAncestor = (el) => { for (let e = el; e; e = e.parentElement) { const cs = getComputedStyle(e); if (e.hasAttribute("inert") || e.hidden || cs.display === "none" || cs.visibility === "hidden") return true;
      if ((cs.overflow !== "visible" || cs.overflowX !== "visible") && e !== el) { const r = e.getBoundingClientRect(); if (r.width < 2 || r.height < 2) { const cl = cs.clipPath; if (!(r.width >= 2 || r.height >= 2) || true) return true; } } } return false; };
  const visible = (el) => { const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false; const cs = getComputedStyle(el); if (parseFloat(cs.opacity) === 0) return false; return !hiddenByAncestor(el) && !(r.width <= 1 && r.height <= 1); };
  const isVH = (el) => { const r = el.getBoundingClientRect(); return r.width <= 1 || r.height <= 1; };
  const scrollClip = (el) => { for (let e = el.parentElement; e; e = e.parentElement) { const cs = getComputedStyle(e); if (["auto", "scroll", "hidden", "clip"].includes(cs.overflowX)) return e; } return null; };

  // overflow
  const de = document.documentElement;
  if (de.scrollWidth > de.clientWidth + 1) {
    out.fail.push(`page scrolls horizontally (scrollWidth ${de.scrollWidth} > ${de.clientWidth})`);
    let n = 0; for (const el of document.body.querySelectorAll("*")) { if (n > 6) break; const r = el.getBoundingClientRect(); if (r.width && (r.right > innerWidth + 1 || r.left < -1) && !scrollClip(el) && visible(el)) { out.fail.push("  overflowing: " + sel(el) + ` (right ${Math.round(r.right)})`); n++; } }
  }
  // tap targets
  const TAP = 'a[href], button, input:not([type=hidden]), select, textarea, summary, [role=button], [role=tab], [role=radio], [role=switch], [role=menuitem], [tabindex]:not([tabindex="-1"])';
  const seen = new Set();
  for (const el of document.querySelectorAll(TAP)) {
    if (!visible(el) || el.disabled) continue;
    if (el.matches("svg, svg *")) continue;
    const cs = getComputedStyle(el); if (cs.display === "inline" && el.tagName === "A") continue;      // inline text links are exempt
    if (el.classList.contains("skip") && el.getBoundingClientRect().top < 0) continue;
    let r = el.getBoundingClientRect();
    if (r.width < MIN_TAP || r.height < MIN_TAP) {
      const label = el.closest("label") || (el.labels && el.labels[0]); if (label) { const lr = label.getBoundingClientRect(); if (lr.width >= MIN_TAP && lr.height >= MIN_TAP) continue; }
    }
    if ((r.width < MIN_TAP - 0.5 || r.height < MIN_TAP - 0.5) && !seen.has(el)) { seen.add(el); out.fail.push(`tap target ${Math.round(r.width)}x${Math.round(r.height)} < 44: ${sel(el)} "${(el.textContent || el.getAttribute("aria-label") || "").trim().slice(0, 24)}"`); }
  }
  // text size + contrast
  const lum = (c) => { const f = (v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(c[0]) + 0.7152 * f(c[1]) + 0.0722 * f(c[2]); };
  const parse = (s) => { const m = s.match(/rgba?\(([^)]+)\)/) || s.match(/color\(srgb ([^)]+)\)/); if (!m) return null; const p = m[1].replace("/", " ").split(/[ ,]+/).filter(Boolean).map(Number); if (s.startsWith("color(")) return [p[0] * 255, p[1] * 255, p[2] * 255, p[3] ?? 1]; return [p[0], p[1], p[2], p[3] ?? 1]; };
  const over = (top, bot) => { const a = top[3]; return [top[0] * a + bot[0] * (1 - a), top[1] * a + bot[1] * (1 - a), top[2] * a + bot[2] * (1 - a), 1]; };
  const effBg = (el) => { const chain = []; for (let e = el; e; e = e.parentElement) { const cs = getComputedStyle(e); if (cs.backgroundImage !== "none") return null; const c = parse(cs.backgroundColor); if (c && c[3] > 0) { chain.push(c); if (c[3] >= 0.99) break; } }
      let base = parse(getComputedStyle(document.documentElement).backgroundColor); if (!base || base[3] === 0) base = matchMedia("(prefers-color-scheme: dark)").matches ? [0, 0, 0, 1] : [255, 255, 255, 1];
      if (chain.length && chain[chain.length - 1][3] >= 0.99) base = chain.pop(); while (chain.length) base = over(chain.pop(), base); return base; };
  const opacityOf = (el) => { let o = 1; for (let e = el; e; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity); return o; };
  const META = "small, label, th, caption, figcaption, legend, sup, [data-meta], .meta, .muted";
  const BODYTAG = new Set(["P", "LI", "TD", "DD", "BLOCKQUOTE"]);
  const bad = { size: new Map(), contrast: new Map() }; let metaCount = 0, bodyChecked = 0, contrastChecked = 0;
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const done = new Set();
  for (let n = walker.nextNode(); n; n = walker.nextNode()) {
    const el = n.parentElement; if (!el || done.has(el) || !n.textContent.trim()) continue; done.add(el);
    if (el.closest("script, style, noscript, title") || !visible(el) || isVH(el) || el.closest(".vh, [data-vh]")) continue;
    const cs = getComputedStyle(el); let size = parseFloat(cs.fontSize);
    if (el.closest("svg")) { const t = el.closest("text") || el; const m = t.getScreenCTM && t.getScreenCTM(); if (m) size *= m.a; }
    const isField = el.matches("input, select, textarea, option");
    const isMeta = el.closest(META) || el.closest("thead"); const isBody = !isMeta && (BODYTAG.has(el.tagName) || (el.closest("p, li, td, dd") && n.textContent.trim().length > 30));
    let min = META_MIN, kind = "text";
    if (isField) { min = BODY_MIN; kind = "field"; } else if (isBody) { min = BODY_MIN; kind = "body"; bodyChecked++; } else if (isMeta) metaCount++;
    if (size < min - 0.3) { const key = `${kind} ${size.toFixed(1)}px < ${min}px`; (bad.size.get(key) || bad.size.set(key, []).get(key)).push(sel(el) + ` "${n.textContent.trim().slice(0, 20)}"`); }
    // contrast
    if (el.matches(":disabled")) continue;
    const fg = parse(cs.color), bg = effBg(el); if (!fg || !bg || fg[3] === 0) continue;
    const alpha = fg[3] * opacityOf(el); const text = over([fg[0], fg[1], fg[2], alpha], bg);
    const L1 = lum(text), L2 = lum(bg), ratio = (Math.max(L1, L2) + 0.05) / (Math.min(L1, L2) + 0.05);
    const large = size >= 24 || (size >= 18.66 && parseInt(cs.fontWeight) >= 700); const need = large ? 3 : 4.5; contrastChecked++;
    if (ratio < need) { const key = `contrast ${ratio.toFixed(2)} < ${need}`; (bad.contrast.get(key) || bad.contrast.set(key, []).get(key)).push(sel(el) + ` "${n.textContent.trim().slice(0, 20)}"`); }
  }
  for (const [k, v] of bad.size) out.fail.push(`${k}: ${v.length} element(s), e.g. ${v.slice(0, 3).join("; ")}`);
  for (const [k, v] of bad.contrast) out.fail.push(`${k}: ${v.length} element(s), e.g. ${v.slice(0, 3).join("; ")}`);
  out.info.push(`text checked: ${contrastChecked} elements (${bodyChecked} body, ${metaCount} metadata)`);
  // form fields: inputs have no text nodes, so measure their computed font size directly (rule 2)
  for (const el of document.querySelectorAll("input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=range]), select, textarea")) {
    if (!visible(el)) continue; const fs = parseFloat(getComputedStyle(el).fontSize);
    if (fs < BODY_MIN - 0.3) out.fail.push(`field ${fs.toFixed(1)}px < 16px (iOS Safari also zooms the page on focus): ${sel(el)}`);
  }
  // long lists (rule 5)
  for (const el of document.querySelectorAll("ul, ol, [role=menu], [role=listbox], [role=tablist], nav, tbody, select")) {
    if (el.closest(".vh, [data-vh]")) continue;
    if (!visible(el) && el.tagName !== "SELECT") continue;
    let items = 0, grouped = false;
    if (el.tagName === "SELECT") { items = el.options.length; grouped = !!el.querySelector("optgroup"); }
    else if (el.tagName === "TBODY") { items = el.querySelectorAll("tr:not(.grp)").length; grouped = el.querySelector("tr.grp, th[scope=rowgroup]") !== null; }
    else { items = [...el.children].filter((c) => c.tagName === "LI" || c.getAttribute("role")).length; grouped = !!el.querySelector("[role=group], h2, h3, .nav-h, li[role=presentation]"); }
    if (items > 7 && !grouped) out.warn.push(`${items} items without grouping: ${sel(el)}`);
  }
  // clipped text without ellipsis
  for (const el of document.querySelectorAll("body *")) { if (!visible(el) || el.closest(".vh, [data-vh]") || el.getBoundingClientRect().height <= 2) continue; const cs = getComputedStyle(el);
    if (cs.overflowX === "hidden" && el.scrollWidth > el.clientWidth + 1 && el.children.length === 0 && el.textContent.trim() && cs.textOverflow !== "ellipsis") out.warn.push(`text clipped without ellipsis: ${sel(el)}`); }
  out.info.push(`page height ${Math.round(de.scrollHeight)}px = ${(de.scrollHeight / innerHeight).toFixed(1)} screens`);
  return out;
}

const browser = await chromium.launch();
let failures = 0, warnings = 0;
for (const url of targets) {
  for (const scheme of SCHEMES) for (const [name, width, height] of VIEWPORTS) {
    const ctx = await browser.newContext({ viewport: { width, height }, colorScheme: scheme, reducedMotion: flags["reduced-motion"] ? "reduce" : "no-preference", hasTouch: name !== "desktop", isMobile: name === "phone" });
    const page = await ctx.newPage(); const errs = [];
    page.on("pageerror", (e) => errs.push("JS error: " + e.message)); page.on("console", (m) => { if (m.type() === "error") errs.push("console error: " + m.text()); });
    await page.goto(url, { waitUntil: "networkidle" }); await page.waitForTimeout(Number(flags.wait ?? 1200));
    for (const c of String(flags.click ?? "").split(",").filter(Boolean)) { try { await page.click(c, { timeout: 3000 }); await page.waitForTimeout(600); } catch { errs.push("could not click " + c); } }
    const r = await page.evaluate(audit); r.fail.push(...errs);
    failures += r.fail.filter((l) => !l.startsWith("  ")).length; warnings += r.warn.length;
    console.log(`\n${r.fail.length ? "FAIL" : "ok  "} ${url.replace(/^file:\/\//, "")} · ${name} ${width}x${height} · ${scheme}${flags["reduced-motion"] ? " · reduced motion" : ""}`);
    for (const l of r.fail) console.log("   FAIL " + l); for (const l of r.warn) console.log("   warn " + l); for (const l of r.info) console.log("   info " + l);
    await ctx.close();
  }
}
await browser.close();
console.log(`\n${failures} failing check(s), ${warnings} warning(s)`);
process.exit(failures ? 1 : 0);
