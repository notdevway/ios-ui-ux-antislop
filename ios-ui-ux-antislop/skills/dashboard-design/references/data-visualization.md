# Data visualization for dashboards

A chart exists to answer a question quickly. Pick the form from the question, label directly, keep the baseline honest, and make it usable without color, a mouse, or vision.

## Choose the chart from the question

| Question | Use | Avoid |
|---|---|---|
| How does X change over time? | line (or area for a single cumulative series), step chart for discrete states | 3D, stacked areas with many series |
| How do categories compare? | horizontal or vertical bars, sorted | pie or donut for more than 3 or 4 slices |
| What is the part of whole? | a stacked single bar, or a few labeled segments | many-slice pies |
| How are two measures related? | scatter with labeled outliers | dual-axis lines that suggest false relations |
| Where am I against a goal? | bullet bar, progress bar, a number with target tick | gauges and speedometers |
| What is the exact value? | a number or a table | a chart that needs a legend lookup |
| Many series at once? | small multiples (same scale) | one chart with 8 lines |
| Trend inside a list or KPI | sparkline (no axes, final value labeled) | full charts in every row |

## Honesty rules

- **Bars start at zero.** Lines may use a non-zero baseline if it's labeled and the change is the point.
- **One y-axis.** If two scales are unavoidable, separate panels instead.
- Same scale across comparable small multiples. Sort bars by value unless there is a natural order.
- Time is continuous and ordered; mark gaps in data, don't interpolate silently.
- Show the comparison period (previous period, target) in a muted tone, directly labeled.
- Real data only. Sample or demo data is labeled as such; never invent figures to fill a layout.
- State the unit and period once, near the chart title or axis.

## Color and the accent

- Default marks in a **neutral** ramp (text/muted tones from the theme). Emphasize the series that answers the question with one stronger tone (often the accent or the darkest neutral).
- Status colors (success, warning, error) only for status, always with an icon or text.
- Never rely on hue alone: direct labels, line-end labels, markers, patterns or dash styles distinguish series. Check for common color-vision deficiencies.
- Keep marks at 3:1 against the background and any text labels at 4.5:1.
- If your project follows a strict "accent only on the main button" rule (see `ux-laws-review.md` in the `ui-screen-rules` skill), draw emphasis with a dark neutral and keep the accent out of charts.
- Ramps for sequential data use lightness steps of one hue; diverging data uses two hues meeting at a neutral midpoint.

## Axes, labels and numbers

- 3 to 5 ticks; 13 px labels; tabular numerals; no rotated labels (shorten or flip to horizontal bars).
- Direct-label the last point or the bar value rather than adding a legend when there are 4 or fewer series.
- Format with `Intl.NumberFormat` (compact notation for large values, currency with its code, fixed decimals per unit). Percent changes show sign and direction by text or glyph plus color.
- Gridlines: light, few, or none; never heavier than the data.
- Say each label once (title, axis and legend shouldn't repeat the metric name).

## Interaction

Hover or focus shows a tooltip with exact values; touch taps to pin; keyboard arrow keys step through points; Esc closes. Provide a crosshair or highlight, not a layout change. Legend toggles use `aria-pressed`. See `dashboard-animations.md`.

## Accessibility

- Wrap each chart in `role="img"` with a short `aria-label` that states the takeaway ("Revenue up 4.1% to 48.2k over the last 30 days"), or make the SVG focusable with a `<title>` and `<desc>`.
- Provide the data in an accessible form: a visually hidden or toggleable `<table>`, or an "export CSV" action that really exports.
- Don't encode information only in color or only in hover.
- Respect reduced motion (the final chart appears at once).

## States

Every chart has: **loading** (skeleton the same size), **empty** (say why: no data for this range, and what to do), **error** (what failed, Retry that really retries), **partial** (some series missing, labeled), and **stale** (timestamp and refresh). Never show a flat zero line when the truth is "no data".

## Implementation notes

- Plain SVG covers most dashboards (line, area, bars, sparklines) with a few dozen lines of code and no dependency. If you use a charting library, choose an open-source one with a license you checked, avoid paid tiers and paid assets, and confirm it supports accessible output and reduced motion.
- Compute scales once, render marks from data, and keep the plot area responsive with a `viewBox`.
- Sparkline: a single polyline, no axes, last value labeled, 24 to 32 px tall.
- Large series: downsample for display, keep exact values in the tooltip and table.

## Checks

- [ ] The chart answers a stated question; the chosen type fits it.
- [ ] Baseline and axes are honest; units and period stated once.
- [ ] Marks readable without color; text 13 px or more; contrast met.
- [ ] Tooltip works with mouse, keyboard and touch.
- [ ] Data available as a table or export; `aria-label` states the takeaway.
- [ ] Loading, empty, error, partial, stale states exist.
