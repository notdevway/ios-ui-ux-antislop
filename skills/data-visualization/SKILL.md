---
name: data-visualization
description: Choose, design and label charts, graphs, tables and KPI displays that are honest and easy to read, including chart type selection, axes, scales, color for data, labeling, legends, small multiples, sparklines, dense dashboards and mobile charts. Use this skill whenever a chart, graph, plot, metric card or data table is created or reviewed, for dashboards, reports, analytics screens or any interface that shows numbers.
---

# Data visualization

A chart answers one question. State the question first, pick the simplest form that answers it, label it so nobody needs a legend lecture, and never distort the data. For the dashboard layout around charts use `dashboard-design`.

## Pick the form by the question

| Question | Use | Avoid |
|---|---|---|
| How much, compare categories | Horizontal bars (sorted) | Pie with many slices, 3D |
| Change over time | Line (many points), columns (few periods) | Area stacks with many series |
| Part of a whole (2-5 parts) | Single stacked bar or donut with direct labels | Pies with similar slices |
| Distribution | Histogram, box plot, dot plot | Averages alone |
| Relationship of two numbers | Scatter, with trend line if useful | Dual axes with unrelated scales |
| Ranking | Sorted bars or a table with in-cell bars | Unsorted lists |
| One key number | Big number with unit, change and period | A gauge for no reason |
| Exact values matter | Table | A chart nobody can read values from |
| Many similar series | Small multiples (one small chart each, same scale) | One chart with ten lines |
| Trend inside a table or card | Sparkline | Full axes in tiny space |

## Honest axes and scales

- Bars start at zero. Lines may use a non-zero baseline when the change is the point, and then say so.
- Do not truncate to exaggerate. Do not stretch aspect ratio to hide or inflate a trend.
- Use the same scale across charts that are meant to be compared.
- Avoid dual y-axes. If unavoidable, label each axis and color-match it to its series.
- Show missing data as a gap, not zero. Mark estimates and incomplete periods (the current day or month) differently.
- Time axes are evenly spaced and in order. Say the time zone or period when it matters.

## Labels and annotation

- Title says the finding or the metric ("Weekly signups, last 12 weeks"), with the unit and period.
- Label lines and bars directly instead of using a legend when there are up to about five series.
- Number format: thousands separators, sensible rounding, units, abbreviations like 1.2M only when space forces it.
- Annotate the one or two things that matter (a launch, an outage, the peak) rather than every point.
- Remove clutter: heavy gridlines, borders, tick marks, redundant labels.

## Color for data

- Use color to encode meaning, not decoration. Grey for context, one strong color for the focus series.
- Categorical palettes: at most about six distinct, color-blind safe hues, plus direct labels or shape and pattern as a second cue.
- Sequential data: one hue from light to dark. Diverging data (above and below a midpoint): two hues with a neutral center.
- Green and red alone never carry good and bad. Add arrows, signs or words.
- Contrast: data marks 3:1 against the background, text 4.5:1. Check dark mode palettes separately.

## KPI cards

A good metric card has: label, value with unit, change versus a stated comparison period with a sign and direction, and optionally a sparkline. Say whether up is good. Do not fill a card with decoration.

## Dense layouts

- Group related charts under a heading. Put the most important at the top-left or first.
- Same chart height in a row. Same date range controls apply to all, with the current range visible.
- Tooltips and hover add detail, but the chart is readable without them (touch and keyboard users cannot hover).
- Tables: right-align numbers, use tabular figures, align decimals, left-align text, sticky header, sort control, sensible default sort.

## Mobile

- One chart per screen section, full width, at least 200px tall.
- Fewer ticks, shorter labels, horizontal bars for long category names.
- Provide a way to read exact values by tap, and a table fallback for screen readers.
- Touch targets for interactive points are at least 44px even if the mark is smaller.

## Accessibility

- Give every chart a text summary of its finding. Expose the data as a table or list for assistive tech.
- Never rely on color alone. Keep contrast. Respect reduced motion for animated charts.

## Honesty checklist

1. Does the chart answer a stated question?
2. Do bars start at zero, and is any non-zero baseline labeled?
3. Are units, period and source of data visible?
4. Is sample or mock data labeled as such, never shown as real figures?
5. Could someone read the main finding in five seconds?
