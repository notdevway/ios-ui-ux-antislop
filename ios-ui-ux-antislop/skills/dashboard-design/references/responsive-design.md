# Responsive behavior

Targets: **desktop, tablet and phone** with no horizontal page scroll, no clipped content, and no needlessly tall phone layouts. Test at roughly 1440 x 900, 820 x 1180 and 390 x 844.

## Breakpoints and what changes

| Width | Navigation | Layout |
|---|---|---|
| ≥ 1200 (desktop) | full sidebar (about 232) or collapsed icon rail (about 64), user-toggleable | multi-column grid; primary chart plus side panel; tables with all columns |
| 768 to 1199 (tablet) | icon rail by default; expands on demand as an overlay | 2 columns; side panels move below or into tabs; table drops low-priority columns |
| < 768 (phone) | no sidebar; **bottom navigation** (3 to 5 destinations, a "More" for the rest) plus a top bar | single column; KPIs in a 2 x 2 or 2 x 3 grid; secondary panels behind tabs or accordions; tables become stacked rows |

Prefer **container queries** for components (a panel adapts to its own width) and media queries for page-level structure.

## Layout recipes

```css
.page { display: flex; min-height: 100dvh; }
.main { flex: 1; min-width: 0; padding: 16px; }              /* min-width: 0 stops grid/flex children forcing overflow */
.grid { display: grid; gap: 12px; grid-template-columns: repeat(auto-fit, minmax(min(100%, 16rem), 1fr)); }
.layout-2 { display: grid; gap: 12px; grid-template-columns: 1fr; }
@media (min-width: 1200px) { .main { padding: 24px; } .layout-2 { grid-template-columns: minmax(0, 2fr) minmax(0, 1fr); } }
```
- Grid and flex children that contain long text, charts or tables need `min-width: 0`.
- Use `100dvh` (not `100vh`) for full-height shells on phones.

## Navigation modes

- **Full / rail (desktop, tablet):** toggle with `aria-expanded`; the rail keeps icons at 44 px targets with tooltips and accessible names. Section headings (grouping) collapse to dividers in the rail.
- **Bottom navigation (phone):** fixed bar 56 to 64 px plus `padding-bottom: env(safe-area-inset-bottom)`; add `viewport-fit=cover` to the viewport meta. Each item is at least 44 x 44; the active item shows icon, label and indicator; the page content gets `padding-bottom` so nothing hides behind the bar.
- **Drawer (phone overflow):** off-canvas panel for secondary destinations, `inert` background, focus trap or restore, Esc closes.
- Navigation never permanently consumes more than about 20% of a desktop or any of a phone screen except the 56 to 64 px bottom bar.
- More than about 7 destinations: group them with headings (rule 5) and put rarely used ones last (rule 8).

## Tables on small screens

Pick one per table and state why:
1. **Stacked rows** (best for 3 to 6 columns): each row becomes a block; cells show a `data-label` caption.
```css
@media (max-width: 639px) {
  thead { position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); }   /* visually hidden, still readable by screen readers */
  tr { display: grid; grid-template-columns: 1fr auto; gap: 2px 12px; padding: 8px 0; }
  td::before { content: attr(data-label); color: var(--muted); font-size: 0.8125rem; display: block; }
}
```
2. **Horizontal scroll inside a wrapper** (wide, comparison tables): `overflow-x: auto` on the wrapper only, sticky first column, a visible scroll affordance. The page itself never scrolls sideways.
3. **Column priority:** hide low-priority columns at tablet width and offer them in a row detail.

## Charts on small screens

SVG with a `viewBox` and `width: 100%`; fewer ticks (about 3 to 5), shorter labels, direct labels instead of legends, 13 px minimum text, tooltip on tap, and a data-table fallback. Don't shrink a desktop chart to unreadable size; change its form (a sparkline plus the key figure) when the width is under about 360.

## Avoiding tall phone layouts

- Prioritize: the primary question and its figure first.
- Collapse secondary panels (accordions, tabs, "Show more") instead of stacking everything.
- KPIs as a compact grid, not a column of full-width cards.
- Reduce chart heights to what the question needs (about 160 to 220 on phone).
- Keep headers short; sticky only what helps (bottom nav, a primary action).
- Target: the overview is about three screens.

## Overflow and clipping rules

- `overflow-wrap: anywhere` on user-generated or ID text; truncate with ellipsis only where a tooltip or expansion gives the full text (see `typography-and-spacing.md`).
- Images and SVG: `max-width: 100%`; fixed-width children only inside scroll wrappers.
- Test with long strings ("Wolfeschlegelsteinhausenbergerdorff"), 200% browser zoom, large system text, and both orientations.

## Gotchas found by testing

- **`[hidden]` loses to your own `display:` rules.** `.btn { display: inline-flex }` beats the browser's `[hidden] { display: none }`, so a control you "hid" stays visible. Add `[hidden] { display: none !important; }` to the base styles.
- **Inline elements ignore `height` and `transform`.** Progress fills, indicators and bars must be `display: block` (or `inline-block`).
- **Collapsed content stays focusable** unless you also set `inert` (or `hidden`) on it. Animate the height, then make it unreachable.
- **SVG text scales with the `viewBox`.** A chart drawn at 640 units and shown 358 px wide renders 13 "px" labels at about 7 px. Build the `viewBox` from the container's real width and redraw on resize so 13 px stays 13 px.

## Test matrix (run it, don't assume)

```bash
node scripts/check_screen.mjs http://localhost:8000/index.html
```
The script loads the page at 1440 x 900, 820 x 1180 and 390 x 844 and reports horizontal overflow (and the offending elements), tap targets under 44 px, text under the size floors, contrast failures and long ungrouped lists. Still check by eye what a script can't see: hierarchy, balance, awkward wrapping, touch ergonomics on a real phone, and Safari-specific behavior.
