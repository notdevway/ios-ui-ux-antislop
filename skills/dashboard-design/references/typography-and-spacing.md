# Typography and spacing for dashboards

Text must look intentional: sized by role, aligned by type of content, never overlapping, truncated on purpose. Floors come from the ten rules: **body and field text 16 px or larger, metadata 13 px or larger, 4.5:1 contrast.**

## Type scale (CSS px; use `rem`)

| Role | Size | Weight | Line height | Notes |
|---|---|---|---|---|
| Page title | 20 to 24 | 600 | 1.25 | one per page; not larger than the content under it deserves |
| Section / panel heading | 16 to 18 | 600 | 1.3 | same size as body, differentiated by weight, or one step up |
| Body, table cells, list items | **16** | 400 | 1.4 | tighten line height before shrinking text |
| Input and select text | **16** | 400 | 1.25 | below 16 px iOS Safari zooms the page on focus |
| KPI value | 24 to 32 | 600 | 1.1 | tabular numerals; a deliberate hero numeral may go to 40 |
| Label / caption / metadata | **13 to 14** | 400 or 500 | 1.3 | never below 13; keep 4.5:1 |
| Chart axis tick | 13 | 400 | 1 | fewer ticks rather than smaller type |

- **Weights:** at most three (400, 500, 600). Don't mix bold and heavy for the same role.
- **Heading hierarchy:** size, weight and color together (not color alone). Don't skip semantic levels; style with classes, mark up with `h1` to `h3` in order.
- **Responsive type:** use `clamp()` only inside narrow ranges and never below the floors, for example `clamp(1.25rem, 1.1rem + 0.8vw, 1.5rem)` for the page title. Body stays 1rem.
- **Letter spacing:** 0 for body; about +0.01 to +0.04em for small uppercase labels (and only when the label carries category information); about -0.01em for large numerals. No tracking on lowercase body text.
- **Font stacks:** prefer system stacks or openly licensed fonts you bundle (check each license). Pair a serif or condensed face for numerals/headings with a clean sans for UI; two families at most.

```css
:root { --font-ui: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif;
        --font-num: ui-serif, "Iowan Old Style", Georgia, serif; }
body { font: 400 1rem/1.4 var(--font-ui); font-variant-numeric: tabular-nums; }
.kpi-value { font: 600 1.75rem/1.1 var(--font-num); letter-spacing: -0.01em; }
input, select, textarea, button { font: inherit; }           /* inherit the 16px, don't reset to 13px */
```

## Alignment

- Text and labels: **left** (start). Numbers and amounts: **right-aligned with tabular numerals**, column header aligned the same way. Status glyphs and short codes: center or left, consistently within a column.
- Align on shared edges: panel titles, table first column and filter controls share a left edge. Baseline-align mixed sizes in one row (`align-items: baseline`).
- Don't center paragraphs. Center only isolated short labels (empty states, tab text).
- Same unit, same decimals within a column; right-align the decimal point by using tabular numerals and fixed decimals.

## Wrapping and truncation

Decide per field, on purpose:

| Content | Behavior |
|---|---|
| Titles, names (single line) | `white-space: nowrap; overflow: hidden; text-overflow: ellipsis; min-width: 0;` plus the full text in `title` and in an accessible way (see below) |
| Descriptions | clamp to 2 to 3 lines (`-webkit-line-clamp`) with an expand control, or let wrap |
| IDs, emails, URLs, hashes | `overflow-wrap: anywhere`, or middle-truncate with JS (`abc12...9xyz`) and a copy button |
| Numbers and currency | never truncate or wrap; widen the column, shorten the unit, or switch to compact notation (`Intl.NumberFormat(undefined, { notation: "compact" })`) |
| Status labels | short fixed vocabulary; no wrapping |
| Long unbroken strings | `overflow-wrap: anywhere` so they can't force horizontal scroll |

```css
.truncate { white-space: nowrap; overflow: hidden; text-overflow: ellipsis; min-width: 0; }
.clamp-2 { display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
.break { overflow-wrap: anywhere; }
```
- A truncated value must stay discoverable: a visible expansion (click or focus), or a tooltip that also opens on keyboard focus. `title` alone is not available on touch or reliably announced, so give the full text to assistive tech (for example a visually hidden span or `aria-label`).
- Avoid awkward wraps: `text-wrap: balance` for headings and short labels, `text-wrap: pretty` for paragraphs where supported; keep a number with its unit using a non-breaking space (`48.2&nbsp;k`).
- Nothing overlaps. If a label can collide with a value, give the pair a grid (`1fr auto`) and let the label truncate.

## Spacing tokens (4 px base)

```css
:root { --s-1: 4px; --s-2: 8px; --s-3: 12px; --s-4: 16px; --s-5: 24px; --s-6: 32px; }
```
| Use | Token |
|---|---|
| inside a control (icon to text) | `--s-2` |
| label to its field (rule 3, small) | `--s-1` to `--s-2` |
| field to field (rule 3, medium) | `--s-4` |
| group to group (rule 3, large) | `--s-6` (at least double the field gap) |
| related items in a panel | `--s-2` to `--s-3` |
| panel padding | `--s-3` to `--s-4` |
| section to section | `--s-5` |
| page padding | `--s-4` (phone), `--s-5` (desktop) |

One scale, no stray values (13 px, 22 px...). The spacing hierarchy must be visible: label gap < field gap < group gap.

## Minimal tap areas without wasting space

Rule 1 sets a 44 px touch box. Keep icons small and give them a 44 px box (`min-width: 44px; min-height: 44px; display: grid; place-items: center`). In dense rows, one 44 px row action beats several small ones; use an overflow menu for secondary actions. Align icon glyphs optically; don't enlarge them to fill the box.

## Checks

- [ ] Body and inputs are 16 px; metadata 13 px or more; headings follow the table.
- [ ] Three weights at most; two families at most.
- [ ] Numbers right-aligned, tabular, consistent decimals.
- [ ] Every truncation is deliberate and recoverable; no clipped, overlapping or orphaned text.
- [ ] Spacing uses the scale; label gap < field gap < group gap.
- [ ] Resize to 320 px wide and zoom to 200%: still readable, no horizontal scroll.
