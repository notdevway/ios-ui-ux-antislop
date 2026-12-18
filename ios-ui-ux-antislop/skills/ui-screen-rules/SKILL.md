---
name: ui-screen-rules
description: Ten standing UI rules to apply to every screen, page, form, dashboard or component you build or change, on iOS, Android or web. Covers tap target size, minimum text size, spacing between labels, fields and groups, immediate progress feedback, list and menu length, text contrast, grouping of related settings, ordering of important items, smart defaults, and progress in multi-step flows. Use this skill whenever creating or editing any user interface, even if the user does not mention these rules, and when auditing a screen against them or against the seven UX laws.
---

# Ten screen rules

Apply these to **every screen you build or change**, then check the result against them before presenting it. They are a floor, not a style: other skills decide how a screen looks, these decide whether it is usable.

<!-- ten-rules:start -->
1. Every tap target is at least 44pt (44px on the web).
2. Body text and text fields are at least 16px.
3. A label sits close over its own field, fields have more space between them, and groups more again.
4. Anything that takes longer than 400ms shows progress right away.
5. No list or menu over about seven items without grouping it.
6. Text contrast is at least 4.5:1 against its background.
7. Related settings sit together in one container.
8. The most important items go first or last.
9. The app handles the complexity: smart defaults, no busywork for people.
10. Flows with steps show how close people are to done.
<!-- ten-rules:end -->

## How to apply each rule

| # | Make it measurable | Typical fix |
|---|---|---|
| 1 | The touchable box is at least 44 x 44 (pt on iOS, CSS px on web). Neighboring targets don't overlap. A small icon gets its 44 px box through padding (or an expanded hit area), not by growing the glyph. | `min-height: 44px; min-width: 44px`, `.frame(minWidth: 44, minHeight: 44)` with `.contentShape(Rectangle())` |
| 2 | Paragraph text, table cell content, list items and input text are 16px or larger (iOS: the `body` text style, 17pt by default). On the web this also stops iOS Safari zooming into inputs below 16px. Captions, axis ticks and metadata may be smaller but never below 13px. | `font-size: 1rem` for inputs; use text styles on iOS |
| 3 | Label-to-field gap is smaller than field-to-field gap, which is smaller than group-to-group gap. A workable ratio is about 4-8 / 16 / 32. | label directly above its field in the same container; `gap` tokens per level |
| 4 | An operation that can exceed 400ms shows progress at once (no waiting before the indicator appears). The control itself shows a pressed or loading state immediately; content areas show a skeleton or a determinate/indeterminate indicator. | disable-and-spin the button, skeleton rows, `ProgressView` |
| 5 | More than about seven siblings in a list, menu, navigation or select gets section headers, grouping, search or progressive disclosure. | `optgroup`, section headings in nav, "More" menu |
| 6 | Text against its actual background is at least 4.5:1 (3:1 for text 24px+ or 18.66px+ bold). Check dark mode, disabled-looking text that still carries information, and text over images or tints. | `scripts/contrast_check.py`, `scripts/check_screen.mjs` |
| 7 | Settings that affect the same thing live in one container (section, card, fieldset), with one heading. | `fieldset` + `legend`, grouped `Form` sections |
| 8 | In a list, nav, toolbar or step list, the most important items sit at the start or the end, and the least used items in the middle (serial position effect). | primary nav item first, account/settings last |
| 9 | Pre-fill what can be known (locale, date range, sensible sort, last choice), detect instead of ask, validate and format for the person, offer one-tap suggestions. A required typed field needs a reason. | defaults, autofill, `textContentType`, input masks that don't fight the user |
| 10 | Any flow with two or more steps shows position and what's left ("Step 2 of 4", a progress bar, or a checklist) from the first step. | step indicator component, header progress |

### Interactions between the rules

- **Rule 1 vs dense layouts:** keep the *visual* element small if you want, but the touchable box stays 44. Compactness then comes from grouping and tighter non-interactive spacing, not from smaller targets.
- **Rule 2 vs dense data:** body and field text stays at 16px. Get density from tight line-height (about 1.35 to 1.45), reduced padding and grouping, and by making secondary information a smaller (13px or more) caption.
- **Rule 4 vs "don't flash spinners":** show feedback immediately, but make it proportionate. A button state or inline skeleton at once is fine; a full-screen blocking spinner for a fast action is not.
- **Rule 8 vs importance by size:** order and emphasis are separate tools. Do both, don't rely on one.

## Checking

- Web: `node scripts/check_screen.mjs <url-or-file>` measures rules 1, 2, 5 and 6 in a real browser at desktop, tablet and phone sizes and reports overflow. (Run from a checkout of this repository.)
- Swift: `python3 scripts/audit_swift.py <sources>` flags small fixed tap targets, fixed font sizes and fake behavior.
- Rules 3, 4, 7, 8, 9, 10 need a human or model read of the screen. Say which rules you verified by measurement and which by inspection. Don't claim a pass you didn't check.
- A review lens based on seven named UX laws is in `references/ux-laws-review.md`.

## Making the rules stick

Claude Code loads `CLAUDE.md`. Copy `templates/CLAUDE.md` from this repository into the root of an app project (or into `.claude/CLAUDE.md`) so the ten rules are loaded in every session there. Other agents that read `AGENTS.md` can use the same text.
