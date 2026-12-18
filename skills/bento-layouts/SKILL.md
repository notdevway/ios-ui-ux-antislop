---
name: bento-layouts
description: Design modular bento-grid layouts of rounded cards for dashboards, home screens, profiles and feature sections, with card size hierarchy, spans, gaps, radius, one hero card, mixed content cards, responsive reflow and consistent internal padding, in light and dark. Use this skill whenever the person wants a bento, card grid, widget-style or modular home screen, a modern finance, smart-home or analytics dashboard, or when a grid of equal cards looks flat and monotonous.
---

# Bento layouts

A bento grid mixes card sizes to create hierarchy: one hero, a few mediums, several small. Cards share radius, padding and surface so the variety comes from size and content, not styling. For data-dense dashboards also read `dashboard-design`; for charts `data-visualization`.

## Structure

1. **Choose the grid:** 12 columns on desktop (or 4 on tablet, 2 on phone) with a consistent gap of 12-16px (8-12px on phone).
2. **Pick the hero card:** the single most important number or action. It spans the most area and may be the only card with a gradient or accent fill.
3. **Assign sizes by importance:**

| Size | Span (desktop) | Typical content |
|---|---|---|
| Hero | 4-5 cols, 2 rows | Total balance, current status, main player |
| Large | 4 cols, 2 rows | Primary chart, list, product card |
| Medium | 3-4 cols, 1-2 rows | Goal progress, secondary chart, payment card |
| Small | 2-3 cols, 1 row | Single metric with delta, toggle, shortcut |

4. **Balance the rows.** Every row should fill the width. Mix tall and short cards so edges interlock. Avoid holes.
5. **Group by meaning** (money in and out together, activity together), not by what is easiest to place.

## Card styling

- One radius for all cards (20-24px), inner elements 10-14px.
- One surface color per theme with a second, lighter step for nested items. Hero card may use the gradient or accent recipe from `color-palette-recipes`.
- Padding 16-20px, identical on all cards. Titles at the top-left in muted text, the main value large below.
- A small round icon button (arrow or expand) at the top-right of a card signals that it opens detail.
- Borders: 1px low contrast on dark, none or very soft shadow on light.

## Content rules

- Each card answers one question. Title, value, optional delta or visual. No more than three text levels.
- Large numbers: tabular figures, bold, with small decimals or units in a lighter weight.
- Deltas: arrow plus sign plus a percentage, in muted success or danger colors.
- Charts inside cards: minimal axes, direct labels, no card inside a card unless it is a list row.
- Lists in cards: 4-6 rows, row height at least 44px, with an "All" link.

## Navigation and header

- A floating pill navigation (rounded, slightly lighter than the page) holds the main sections. The active item is a filled light or white pill.
- Right side: notifications, settings and an avatar, each a 44px round button.
- Keep the header light. The first row of cards starts close below it.

## Responsive behavior

| Width | Layout |
|---|---|
| Wide desktop | 12 columns, hero and large cards side by side |
| Laptop | 8 columns, some cards reflow below |
| Tablet | 4 columns, hero spans all, others in pairs |
| Phone | Single column in priority order. Small metric cards can sit two per row |

- Order for the phone is by importance, not by desktop position. Hero first, then the next most used card.
- Never shrink text below 14px to keep a desktop layout. Reflow instead.

## Implementation notes

- Use CSS grid with `grid-template-columns: repeat(12, 1fr)`, `grid-auto-rows` with a base row height, and `grid-column: span N` for sizes. In native apps use lazy grids with variable spans.
- Cards are components with slots (header, value, visual, footer) so every card has the same structure.
- Provide loading skeletons that match card sizes and empty states per card (`ui-states`).

## Check

- One hero, clearly the largest or brightest.
- Consistent gaps, radius, padding.
- Every card has a purpose, a title and a real value.
- Works at 390px, 768px and 1280px with no horizontal scroll.
- Text and chart contrast measured in both themes.
