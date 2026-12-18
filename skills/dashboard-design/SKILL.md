---
name: dashboard-design
description: Design and build compact, information-dense, art-directed dashboards (analytics, admin, business, creator, finance, user, SaaS and mobile dashboards) with purposeful animation, collapsible navigation, readable typography and responsive behavior on desktop, tablet and phone. Use this skill whenever the user asks for a dashboard, admin panel, analytics view, KPI overview, control panel, back-office or reporting screen, or says a dashboard wastes space, looks like a generic AI template, has oversized cards or headings, or breaks on mobile. Also use it to audit or fix an existing dashboard.
---

# Dashboard design and space intelligence

Goal: a dashboard that is compact, elegant, animated with purpose, highly usable, and visibly designed for *this* product, not a template.

Apply the ten standing rules in `ui-screen-rules` to every dashboard (44 px targets, 16 px body and fields, spacing hierarchy, immediate progress, grouping, 4.5:1 contrast). For native iPhone dashboards also use `ios-design-intelligence` and `ios-ui-build`; this skill's layout, typography and chart rules apply to web and responsive dashboards and carry over to native in spirit.

## Workflow (do these in order)

1. **Understand the product.** Who uses it, how often, and what decision does it support? Name the single question the first screen must answer. If unknown, state your assumption in one line and proceed.
2. **Choose the structure** from `references/dashboard-layouts.md` (type archetypes plus variation levers). Never default to "sidebar + four KPI cards + a chart + a table" unless the product truly calls for it, and say why if you use it.
3. **Set the hierarchy.** One focal element, a primary action, three emphasis levels. Decide the tokens first (color, type, spacing, radius, motion) using `ios-design-intelligence/themes` or your own contrast-checked theme.
4. **Build compactly** (rules below) with real data shapes, real states (loading, empty, error, partial) and honest placeholders. Never present invented numbers as real; label sample data.
5. **Add meaningful animation** from `references/dashboard-animations.md`. Every animation needs a job and a reduced-motion version.
6. **Wire real interactions.** Every control works: tabs switch content, filters filter, sort sorts, export exports, collapse collapses. No decorative buttons.
7. **Verify responsive behavior** at desktop, tablet and phone (`references/responsive-design.md`). Run the checker.
8. **Audit** (questions below), fix what fails, then present. Report what you measured and what you only inspected.

## Compact-layout rules (strict)

Wasted space is a defect. Defaults for web (CSS px), tuned to still meet the ten rules:

- **Spacing:** page padding 16 (phone) to 24 (desktop). Gap between related items 8 to 12, between sections 24. Card or panel padding 12 to 16, never above 20. Use the 4 px scale in `typography-and-spacing.md`.
- **Headings:** page title 20 to 24 px, section heading 16 to 18 px, panel title 16 px semibold. No heading above 28 px except a deliberate hero numeral. No heading taller than the content it introduces.
- **Controls:** 44 px tall (rule 1), not 56. Horizontal padding 12 to 16. No oversized buttons, no full-width buttons on desktop unless in a narrow form.
- **Cards:** a card is for self-contained, independently actionable or movable content. Everything else is a *section* (heading plus hairline rule) or a *strip* (one container holding several related figures). No card inside a card; no one-card-per-component.
- **Labels:** say each thing once. A unit or metric name appears in one place (column header, axis, or legend), not repeated in the title, axis, legend and tooltip. Drop labels the layout already makes obvious.
- **Empty space:** whitespace separates groups; it never pads a half-empty panel. If a panel's content fills under about half its box, shrink it, merge it or give it more content. The first screen on desktop should show at least three distinct information groups.
- **Decoration:** none unless it is the product's one signature move and costs no space (a rule, a numeral style, a tonal band).
- **Navigation:** compact by default (rail or top bar), never a permanent wide sidebar that eats the data (`responsive-design.md`).
- **Height:** read the answer without long scrolling. Desktop: the primary question is answered in the first viewport. Phone: group, tab or collapse secondary content so the overview is about three screens, not ten.
- **Grouping:** related facts sit together in one container; unrelated ones are separated by space or a rule.
- **Ordering:** most important first or last (rule 8). KPIs, nav, table columns and actions follow it.

## Reference map (read what the task needs)

| File | Use for |
|---|---|
| `references/dashboard-layouts.md` | structure per dashboard type, variation levers, compact grid and card policy |
| `references/dashboard-animations.md` | purposeful animation recipes (CSS/JS), tokens, reduced motion, performance |
| `references/responsive-design.md` | navigation modes, breakpoints, tables and charts on small screens, overflow rules, test matrix |
| `references/typography-and-spacing.md` | type scale, truncation and wrapping, alignment, numerals, spacing tokens |
| `references/data-visualization.md` | choosing charts, honest axes, color, direct labels, accessibility, states |

## Verification (from a checkout of this repository)

```bash
python3 -m http.server 8000 --directory <folder-with-your-dashboard>      # serve it
node scripts/check_screen.mjs http://localhost:8000/index.html           # overflow, tap targets, font sizes, contrast, long lists at 3 viewports
python3 scripts/squint_test.py http://localhost:8000/index.html --expect h1 --expect "[data-primary]"   # blurred screenshot + what stands out
```
If the tools can't run in the current environment, say so and state what remains unverified. The checker measures; it doesn't judge taste.

## Final audit (answer each, fix before presenting)

1. Is screen space used efficiently? Is any panel mostly empty?
2. Are any cards bigger than their content needs, or is everything boxed?
3. Are headings appropriately sized and the hierarchy obvious?
4. Is all text readable (16 px body, 13 px minimum for metadata, 4.5:1 contrast)?
5. Are related elements grouped, and is each thing labeled once?
6. Is navigation compact, and does it adapt at tablet and phone?
7. Are animations smooth, purposeful, reduced-motion safe, and never in the way?
8. Does every control work, and does every state (loading, empty, error) exist?
9. Does it look art-directed for this product and avoid generic AI dashboard patterns (see `anti-ai-slop.md` in the `ios-design-intelligence` skill, if installed)?

## Output

Deliver the code, then a short note: the structure chosen and why, tokens used, which animations and why, which checks were run with their results, and what was not verified (for example real-device Safari, screen readers).

## Related

For modular card grids see `bento-layouts`, for glass or dark surfaces `glass-and-depth-ui`, and for palettes `color-palette-recipes`.
