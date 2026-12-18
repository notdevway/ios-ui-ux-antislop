#!/usr/bin/env python3
"""End-to-end behavior tests for examples/dashboard (real Chromium via Playwright).

Serves examples/dashboard on a temporary port, then checks that the controls really work and that the
motion rules hold. Usage: python3 tests/dashboard.e2e.py
"""
import contextlib, http.server, pathlib, socket, threading, functools, sys, re, csv, io
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent / "examples" / "dashboard"
with contextlib.closing(socket.socket()) as s:
    s.bind(("127.0.0.1", 0)); PORT = s.getsockname()[1]
handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=str(ROOT))
handler.log_message = lambda *a, **k: None
srv = http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{PORT}/index.html"

passed, failed = [], []
def check(name, cond, detail=""):
    (passed if cond else failed).append(name)
    print(("PASS " if cond else "FAIL ") + name + (f"  [{detail}]" if detail and not cond else ""))

def tip_shown(pg): return pg.eval_on_selector("#tip", "e => !e.hidden && getComputedStyle(e).opacity === '1'")

def money(t): return float(re.sub(r"[^\d.]", "", t))

with sync_playwright() as p:
    b = p.chromium.launch()

    # ---------- desktop behavior
    ctx = b.new_context(viewport={"width": 1440, "height": 900}, accept_downloads=True)
    page = ctx.new_page(); errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(URL + "#overview"); page.wait_for_selector("#strip .kpi"); page.wait_for_timeout(900)

    check("no JavaScript errors on load", not errors, "; ".join(errors))
    check("sidebar starts expanded on desktop", page.get_attribute("body", "data-nav") == "full")
    check("first KPI is revenue, shown first (rule 8)", "Revenue" in page.inner_text("#strip .kpi:first-child"))
    rev30 = page.inner_text("#strip .kpi:first-child .vh")
    check("count-up ends exactly on the real value", page.inner_text("#strip .kpi:first-child .num") == rev30, f"{page.inner_text('#strip .kpi:first-child .num')} vs {rev30}")
    check("chart line draw finished (dashoffset 0)", page.eval_on_selector("#chart .line", "e => getComputedStyle(e).strokeDashoffset") in ("0px", "0"))
    check("entrance items all visible after animation", all(float(v) == 1.0 for v in page.eval_on_selector_all(".reveal", "els => els.map(e => getComputedStyle(e).opacity)")))
    delays = page.eval_on_selector_all(".reveal", "els => els.map(e => parseFloat(getComputedStyle(e).animationDelay))")
    check("stagger spread within the 0.6s cap and starts at 0", delays and delays[0] == 0 and max(delays) <= 0.6 + 1e-6, str(delays))

    fills = page.eval_on_selector_all("#sources .fill", "els => els.map(e => e.getBoundingClientRect().width / e.parentElement.getBoundingClientRect().width)")
    check("source bars are drawn in proportion (largest fills its track, others shorter)", len(fills) == 5 and abs(fills[0] - 1) < 0.02 and all(0 < f <= 1.001 for f in fills) and fills[-1] < fills[0], str(fills))
    page.click('[data-range="7d"]'); page.wait_for_timeout(150)
    rev7 = page.inner_text("#strip .kpi:first-child .vh")
    check("date range switch changes the KPI values", rev7 != rev30, f"{rev30} -> {rev7}")
    check("range indicator moved to the 7-day button", page.get_attribute('[data-range="7d"]', "aria-checked") == "true")
    check("chart has 7 points after switching to 7 days", page.eval_on_selector_all("#chart table tbody tr", "r => r.length") == 7)
    page.click('[data-range="30d"]')

    page.click("#tab-orders"); page.wait_for_timeout(150)
    check("metric tab switches the chart to orders", "Orders" in page.get_attribute("#chart svg", "aria-label"))
    page.focus("#tab-orders"); page.keyboard.press("ArrowLeft"); page.wait_for_timeout(100)
    check("arrow keys move between tabs", page.get_attribute("#tab-revenue", "aria-selected") == "true")

    page.focus("#chart svg"); page.keyboard.press("ArrowLeft")
    page.wait_for_timeout(250)
    check("keyboard shows the chart tooltip", tip_shown(page) and "prev." in page.inner_text("#tip"))
    page.keyboard.press("Escape")
    page.wait_for_timeout(250)
    check("Escape hides the tooltip", not tip_shown(page))
    box = page.locator("#chart svg").bounding_box(); page.mouse.move(box["x"] + box["width"] * 0.6, box["y"] + 80); page.wait_for_timeout(120)
    page.wait_for_timeout(200)
    check("pointer hover shows the tooltip", tip_shown(page))

    ind_before = page.eval_on_selector("#navind", "e => e.style.transform")
    page.click('.side [data-view="orders"]'); page.wait_for_timeout(400)
    check("route changes to Orders and title updates", page.inner_text("#title") == "Orders" and page.get_attribute('.side [data-view="orders"]', "aria-current") == "page")
    check("nav indicator moved", page.eval_on_selector("#navind", "e => e.style.transform") != ind_before)
    check("Export is available on Orders; range control is hidden", page.is_visible("#export") and not page.is_visible("#range"))

    rows_all = page.eval_on_selector_all("#orders-table tbody tr:not(.grp)", "r => r.length")
    check("orders are grouped under day headings (rule 5)", page.eval_on_selector_all("#orders-table tr.grp", "r => r.length") >= 2 and rows_all == 8)
    check("filter panel starts collapsed and inert", page.get_attribute("#filters-panel", "data-open") == "false" and page.eval_on_selector("#filters-inner", "e => e.hasAttribute('inert')"))
    page.click("#filters-toggle"); page.wait_for_timeout(450)
    check("filters expand with aria-expanded", page.get_attribute("#filters-toggle", "aria-expanded") == "true" and not page.eval_on_selector("#filters-inner", "e => e.hasAttribute('inert')"))
    page.select_option("#f-channel", "Direct")
    rows_direct = page.eval_on_selector_all("#orders-table tbody tr:not(.grp)", "r => r.length")
    check("channel filter filters the table", rows_direct == 2, f"{rows_direct}")
    page.fill("#f-min", "100")
    check("minimum-amount filter combines with channel", page.eval_on_selector_all("#orders-table tbody tr:not(.grp)", "r => r.length") == 1)
    page.fill("#f-min", "99999")
    check("empty result explains itself and offers Clear filters", page.is_visible("#clear-filters"))
    page.click("#clear-filters")
    check("Clear filters restores all rows", page.eval_on_selector_all("#orders-table tbody tr:not(.grp)", "r => r.length") == 8)

    # rule 3: label < field < group spacing, measured
    g = page.evaluate("""() => { const q = (s) => document.querySelector(s).getBoundingClientRect();
      const lab = q('label[for=f-status]'), sel = q('#f-status'), min = q('label[for=f-min]');
      const fs1 = q('#filters fieldset:nth-of-type(1) .fields'), fs2 = q('#filters fieldset:nth-of-type(2) legend');
      return { label: sel.top - lab.bottom, field: min.top - sel.bottom, group: fs2.top - fs1.bottom }; }""")
    check("spacing hierarchy: label gap < field gap < group gap (rule 3)", g["label"] < g["field"] < g["group"], str(g))

    with page.expect_download() as dl:
        page.select_option("#f-channel", "Direct"); page.click("#export")
    path = dl.value.path(); text = pathlib.Path(path).read_text()
    rows = list(csv.reader(io.StringIO(text)))
    check("Export CSV downloads the *filtered* rows with a header", rows[0][0] == "Order" and len(rows) == 3, f"{len(rows)} rows")
    page.click("#clear-filters") if page.is_visible("#clear-filters") else page.select_option("#f-channel", "all")

    page.click('#view-orders [data-order="A-1048"]'); page.wait_for_timeout(100)
    check("order detail dialog opens with its lines", page.evaluate("document.querySelector('#detail').open") and "Linen throw" in page.inner_text("#detail-lines"))
    page.keyboard.press("Escape")
    check("dialog closes with Escape", not page.evaluate("document.querySelector('#detail').open"))

    cust = page.eval_on_selector('#orders-table td[data-col="customer"][title^="Wolfeschlegel"]', "e => ({ellipsis: getComputedStyle(e).textOverflow, title: e.title})")
    check("long customer names are set to truncate with an ellipsis and keep the full text in title", cust["ellipsis"] == "ellipsis" and len(cust["title"]) > 40)

    page.click("#collapse"); page.wait_for_timeout(700)
    w = page.eval_on_selector("#side", "e => e.getBoundingClientRect().width")
    check("sidebar collapses to the icon rail", page.get_attribute("body", "data-nav") == "rail" and abs(w - 64) < 1 and page.get_attribute("#collapse", "aria-expanded") == "false", f"width {w}")
    check("rail links keep accessible names", page.eval_on_selector_all(".side .nav-link", "ls => ls.every(l => l.textContent.trim().length > 0)"))
    page.click("#collapse"); page.wait_for_timeout(700)
    check("sidebar expands back", page.get_attribute("body", "data-nav") == "full")

    page.click('.side [data-view="settings"]'); page.wait_for_timeout(200)
    check("Settings view hides Export and the range control", not page.is_visible("#export") and not page.is_visible("#range"))
    page.check("#s-motion")
    check("'Reduce animations' setting applies immediately", page.get_attribute("html", "data-motion") == "off")
    ctx.close()

    # ---------- reduced motion (OS preference)
    ctx = b.new_context(viewport={"width": 1440, "height": 900}, reduced_motion="reduce")
    pg = ctx.new_page(); pg.goto(URL + "#overview"); pg.wait_for_selector("#strip .kpi"); pg.wait_for_timeout(150)
    check("reduced motion: KPI shows the final value at once (no count-up)", pg.inner_text("#strip .kpi:first-child .num") == pg.inner_text("#strip .kpi:first-child .vh"))
    check("reduced motion: chart line fully drawn at once", pg.eval_on_selector("#chart .line", "e => getComputedStyle(e).strokeDashoffset") in ("0px", "0"))
    check("reduced motion: animations collapse to ~0s", pg.eval_on_selector("#chart .line", "e => parseFloat(getComputedStyle(e).animationDuration) < 0.01"))
    ctx.close()

    # ---------- tablet: truncation must really occur and stay recoverable
    ctx = b.new_context(viewport={"width": 820, "height": 1180}); pg = ctx.new_page()
    pg.goto(URL + "#orders"); pg.wait_for_selector("#orders-table tbody tr"); pg.wait_for_timeout(300)
    c = pg.eval_on_selector('#orders-table td[data-col="customer"][title^="Wolfeschlegel"]', "e => ({clipped: e.scrollWidth > e.clientWidth, shown: e.clientWidth, full: e.title.length})")
    check("tablet: the long name is clipped by an ellipsis (not overflowing the table)", c["clipped"] and pg.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"), str(c))
    check("tablet: sidebar defaults to the icon rail", pg.get_attribute("body", "data-nav") == "rail")
    ctx.close()

    # ---------- error + retry (real failing request, then success)
    ctx = b.new_context(viewport={"width": 1440, "height": 900}); pg = ctx.new_page()
    state = {"fail": True}
    def handler(route):
        route.abort() if state["fail"] else route.continue_()
    pg.route("**/data.json", handler)
    pg.goto(URL + "#overview"); pg.wait_for_selector("#error:not([hidden])")
    check("failed load shows an error with Retry and renders no fake data", pg.is_visible("#retry") and pg.query_selector("#strip .kpi") is None)
    state["fail"] = False; pg.click("#retry"); pg.wait_for_selector("#strip .kpi", timeout=5000)
    check("Retry really reloads and the error clears", not pg.is_visible("#error"))
    ctx.close()

    # ---------- phone
    ctx = b.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    pg = ctx.new_page(); pg.goto(URL + "#overview"); pg.wait_for_selector("#strip .kpi"); pg.wait_for_timeout(700)
    check("phone: sidebar hidden, bottom navigation visible", not pg.is_visible("#side") and pg.is_visible(".bottom"))
    bw = pg.eval_on_selector_all(".bottom a", "ls => ls.map(l => Math.round(l.getBoundingClientRect().width))")
    check("phone: bottom nav items are at least 44px wide", all(x >= 44 for x in bw), str(bw))
    check("phone: no horizontal scroll", pg.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"))
    pg.click('.bottom [data-view="orders"]'); pg.wait_for_timeout(200)
    check("phone: stacked order rows (header hidden, rows are flex)", pg.eval_on_selector("#orders-table tbody tr:not(.grp)", "e => getComputedStyle(e).display") == "flex")
    check("phone: orders page has no horizontal scroll", pg.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"))
    ctx.close(); b.close()

srv.shutdown()
print(f"\n{len(passed)} passed, {len(failed)} failed")
sys.exit(1 if failed else 0)
