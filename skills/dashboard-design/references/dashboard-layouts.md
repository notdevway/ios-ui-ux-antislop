# Dashboard layouts and compact layout intelligence

## 1. Pick the structure from the product, not from habit

Ask: **What decision does this screen support, how often, and by whom?** The answer picks the archetype. Then change at least three variation levers (section 3) so the result isn't the same template again.

| Type | The first screen answers | Hero element | Structure that tends to fit |
|---|---|---|---|
| **Analytics** | "What changed, and why?" | one primary time series with comparison | chart-led canvas with a compact filter bar and a ranked breakdown beside it |
| **Admin / back-office** | "What needs my action?" | a work queue (tickets, approvals, flags) | table-first with saved views, bulk actions, a slim status strip |
| **Business / executive** | "Are we on track?" | goal vs actual | a short scorecard strip, one trend, 2 to 3 exceptions; very few widgets |
| **Creator** | "How is my work doing, what do I do next?" | latest release performance | feed of content with per-item stats, one growth chart, a next-action prompt |
| **Finance** | "Where is the money, what's due?" | balance or cash position | ledger-style numerals, account list, upcoming items; precision beats decoration |
| **User / personal home** | "What's mine, what's next?" | today's items or progress | a single column or two, large touch targets, one primary action |
| **SaaS (product usage)** | "Is the product working for me?" | usage vs plan, health, onboarding progress | a setup/usage band, key entities table, activity stream |
| **Mobile** | "The one thing I check on the go" | one number plus trend | stacked priorities, bottom navigation, swipe or tab between sections |

### Skeletons (not templates; adapt them)

```
Analytics            Admin                   Business             Creator
┌─┬──────────────┐   ┌──────────────────┐    ┌────────────────┐   ┌─┬───────────┐
│ │ filters  [A] │   │ nav tabs    [A]  │    │ scorecard strip │   │ │ next step │
│ ├────────┬─────┤   ├──────┬───────────┤    ├────────┬───────┤   │ ├──────┬────┤
│ │ chart  │rank │   │queue │ detail    │    │ trend  │ risks │   │ │ feed │chart│
│ ├────────┴─────┤   │table │ (master-  │    └────────┴───────┘   │ │ w/stats │  │
│ │ table        │   │      │  detail)  │                          └─┴──────┴────┘
└─┴──────────────┘   └──────┴───────────┘
Finance              User                    SaaS                 Mobile
┌────────────────┐   ┌──────────┐            ┌────────────────┐   ┌──────────┐
│ balance  ledger│   │ today    │            │ setup/usage    │   │ big no.  │
├───────┬────────┤   │ items [A]│            ├───────┬────────┤   │ trend    │
│accounts│upcoming│   │ progress │            │entities│activity│   │ list     │
└───────┴────────┘   └──────────┘            └───────┴────────┘   ├──────────┤
                                                                   │ bottom nav│
[A] = the single primary action                                   └──────────┘
```

## 2. Compact layout intelligence

**Rule of thumb:** every pixel either carries information, groups information, or separates groups. If it does none, remove it.

### Sizing budget (CSS px, desktop 1440 wide; scale proportionally)

| Region | Target | Notes |
|---|---|---|
| Top bar | 48 to 56 tall | page title, one primary action, date or filter. No hero banners |
| Sidebar | 224 to 248 expanded, 64 to 72 as an icon rail | collapsible; see `responsive-design.md` |
| KPI strip | 72 to 96 tall | one container, 3 to 5 figures, each: label (13 to 14 px), value (24 to 32 px), delta, optional sparkline |
| Chart panel | 240 to 320 tall | height follows the question, not a ratio habit |
| Table row | 44 min if the row or its actions are tappable (rule 1); 32 to 40 if read-only | 16 px text; tighten padding before shrinking type |
| Panel padding | 12 to 16 | never above 20 |
| Gaps | 8 to 12 related, 24 between sections | one scale, see `typography-and-spacing.md` |

### Card policy

Use a **card** only if the content is self-contained *and* independently actionable, movable, or has its own lifecycle (a draggable widget, an item with its own menu). Otherwise use:

- **Section:** heading + hairline rule + content on the page surface.
- **Strip:** one bordered container with dividers holding 3 to 5 related figures (instead of four separate KPI cards).
- **Ledger:** rows separated by hairlines, label left, value right, tabular numerals.
- **Split:** master list left, detail right, sharing one container.
- **Band:** a full-width tonal strip for status or setup progress.

No card inside a card. A shadow or border on every region means nothing has priority.

### Anti-waste checklist

- [ ] No panel under about half full; no region taller than its content needs.
- [ ] No heading larger than the content block under it deserves; no 40 px "Dashboard" title.
- [ ] No repeated labels (metric named in title, axis, legend and tooltip).
- [ ] No oversized buttons, icons or avatars; no illustration filling a data screen.
- [ ] No decorative gradient or blob taking layout space.
- [ ] No forced equal-width, equal-height grid when content differs; sizes follow importance.
- [ ] No pagination for 8 rows; no "load more" for 5 items.
- [ ] Related items grouped; related actions together; filters one bar, not scattered.

## 3. Variation levers (change at least three per project)

| Lever | Options |
|---|---|
| **Structure** | icon rail + canvas · top bar + tabs · master-detail split · queue-first · timeline/stream · command-bar-first with panels on demand |
| **Emphasis device** | one giant numeral · sparkline strip · map · ranked list · ledger · progress band |
| **Density** | airy-compact (reading) · dense (operators) · glanceable (mobile) |
| **Type voice** | editorial serif numerals · neutral grotesque · monospaced ledger · condensed headlines |
| **Color temperature** | warm paper · cool slate · dark console · high-contrast mono |
| **Chart language** | thin lines + direct labels · bars with value labels · small multiples · step charts · heat strips |
| **Signature move (pick one)** | ledger rules · oversized tabular numerals · tonal bands · bracketed section numbers · quiet status glyph system |

Procedure: (1) write the product's primary question; (2) choose the archetype; (3) pick one option per lever, different from the last dashboard you made; (4) write the choice in two lines of the design note; (5) build.

## 4. Grouping patterns that save space

- **Strip instead of 4 KPI cards:** one row, dividers between figures, shared background.
- **Tabs or segmented control** for peer views of the same data (Overview, Retention, Acquisition), not stacked duplicate charts.
- **Inline expansion** (disclosure) for secondary detail, instead of a new page or a permanent panel.
- **Compact status:** a glyph plus a short word (not a colored pill with a paragraph).
- **Combine label and value:** "Revenue 48.2k  +4.1%" in one line.
- **Table over cards** whenever items share attributes.

## 5. Mobile density

Priority-ordered single column; KPI figures in a 2 x 2 or 2 x 3 grid; secondary panels behind tabs or accordions; bottom navigation with at most 5 destinations; sticky primary action. Details in `responsive-design.md`.
