#!/usr/bin/env python3
"""Squint test: screenshot a page, blur it, and report what still stands out.

Usage:
  python3 scripts/squint_test.py <url-or-file> [--expect SELECTOR ...] [--width 1440] [--height 900]
                                 [--blur RADIUS] [--top 8] [--out squint-out] [--click SELECTOR ...] [--dark]

Writes <out>/before.png, <out>/blurred.png and <out>/compare.png (before | blurred).
Salience is measured on the blurred image: how far each cell's brightness and colourfulness is from the
page's typical value. Each --expect selector (headline, main button, product image...) must rank in the
top 15% of cells by mean salience, or the test reports it as not standing out. The ranking is a
heuristic that models contrast and size only; judge the compare.png by eye as well.
"""
import argparse, pathlib, sys
import numpy as np
from PIL import Image, ImageFilter
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument("target"); ap.add_argument("--expect", action="append", default=[]); ap.add_argument("--click", action="append", default=[])
ap.add_argument("--width", type=int, default=1440); ap.add_argument("--height", type=int, default=900)
ap.add_argument("--blur", type=float, default=None); ap.add_argument("--top", type=int, default=8)
ap.add_argument("--out", default="squint-out"); ap.add_argument("--dark", action="store_true"); ap.add_argument("--wait", type=int, default=1200)
a = ap.parse_args()
url = a.target if a.target.startswith(("http:", "https:", "file:")) else pathlib.Path(a.target).resolve().as_uri()
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True)
radius = a.blur if a.blur is not None else max(4.0, a.width / 90)
CELL = 24

with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": a.width, "height": a.height}, color_scheme="dark" if a.dark else "light")
    pg.goto(url, wait_until="networkidle"); pg.wait_for_timeout(a.wait)
    for c in a.click: pg.click(c); pg.wait_for_timeout(500)
    pg.screenshot(path=out / "before.png")
    before = Image.open(out / "before.png").convert("RGB")
    blurred = before.filter(ImageFilter.GaussianBlur(radius)); blurred.save(out / "blurred.png")
    cmp = Image.new("RGB", (before.width * 2 + 20, before.height), (128, 128, 128)); cmp.paste(before, (0, 0)); cmp.paste(blurred, (before.width + 20, 0)); cmp.save(out / "compare.png")

    arr = np.asarray(blurred).astype(float) / 255.0
    lum = 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]
    sat = arr.max(axis=2) - arr.min(axis=2)
    score = np.abs(lum - np.median(lum)) + 0.8 * np.abs(sat - np.median(sat))
    H, W = score.shape; gh, gw = H // CELL, W // CELL
    grid = score[: gh * CELL, : gw * CELL].reshape(gh, CELL, gw, CELL).mean(axis=(1, 3))
    thresh = np.percentile(grid, 85)

    def describe(x, y):
        return pg.evaluate("""([x, y]) => { let e = document.elementFromPoint(x, y); if (!e) return null;
            const big = e.closest('button, a, h1, h2, h3, img, svg, canvas, input, select, [data-primary], table, li') || e;
            const t = (big.textContent || big.getAttribute('aria-label') || '').trim().replace(/\\s+/g, ' ').slice(0, 28);
            return big.tagName.toLowerCase() + (big.id ? '#' + big.id : big.classList[0] ? '.' + big.classList[0] : '') + (t ? ' "' + t + '"' : ''); }""", [x, y])

    order = np.dstack(np.unravel_index(np.argsort(-grid, axis=None), grid.shape))[0]
    seen, top = set(), []
    for r, c in order:
        d = describe(int(c * CELL + CELL / 2), int(r * CELL + CELL / 2))
        if d and d not in seen:
            seen.add(d); top.append((float(grid[r, c]), d))
        if len(top) >= a.top: break
    print(f"Blur radius {radius:.1f}px. What stands out most after blurring (score, element):")
    for s, d in top: print(f"  {s:.3f}  {d}")

    bad = 0
    for sel in a.expect:
        box = pg.evaluate("""(s) => { const e = document.querySelector(s); if (!e) return null; const r = e.getBoundingClientRect(); return [r.left, r.top, r.width, r.height]; }""", sel)
        if not box or box[2] < 1 or box[3] < 1: print(f"  FAIL expected {sel!r}: not found or not visible"); bad += 1; continue
        x0, y0, w, h = box
        c0, r0 = max(0, int(x0 // CELL)), max(0, int(y0 // CELL)); c1, r1 = min(gw, int((x0 + w) // CELL) + 1), min(gh, int((y0 + h) // CELL) + 1)
        region = grid[r0:r1, c0:c1]
        if region.size == 0: print(f"  FAIL expected {sel!r}: outside the screenshot (scroll position)"); bad += 1; continue
        peak = float(region.max()); rank = float((grid > peak).sum()) / grid.size * 100
        ok = peak >= thresh
        print(f"  {'ok  ' if ok else 'FAIL'} {sel!r} peak salience {peak:.3f} (top {rank:.0f}% of the screen; needs top 15%)")
        bad += not ok
    print(f"images: {out}/before.png  {out}/blurred.png  {out}/compare.png")
    b.close()
sys.exit(1 if bad else 0)
