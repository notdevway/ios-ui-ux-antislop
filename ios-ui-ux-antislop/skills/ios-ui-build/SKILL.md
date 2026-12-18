---
name: ios-ui-build
description: Build iPhone app screens that feel native instead of like a website inside an app. Use this skill whenever the user is designing or coding iOS UI in SwiftUI, UIKit, React Native, Expo or Flutter, or asks for a screen, tab bar, list, form, sheet, settings page, profile page, empty state or onboarding screen for an iPhone app, even if they never say "iOS guidelines". Also use it when a vibe-coded mobile app looks generic, web-like or cramped on a phone.
---

# Build native-feeling iOS screens

Goal: screens that an iPhone user understands without thinking, because they behave like the rest of iOS.

> Apply the ten standing rules in `ui-screen-rules` to every screen you build or change.
>
> For a distinctive visual identity, a real color/theme system, motion, icons, depth, and honest loading/auth/checkout behavior, also use `ios-design-intelligence`. This skill covers platform behavior; that one covers look, feel and truthful interaction.

## Workflow

1. **State the screen's one job** in a sentence ("let the user log a watering"). Name the single primary action. If you can't, the screen is doing too much; split it.
2. **Pick the navigation pattern** (table below) before drawing anything.
3. **Use system components first.** Custom UI only where the product needs a distinct identity, and even then keep system behavior (swipe back, sheets, keyboards, haptics).
4. **Build all states**, not only the happy path: loading, empty, error, offline, long text, many items, zero items.
5. **Check the result** against `references/checklist.md`, on the smallest and the largest current iPhone sizes, in light and dark mode, at default and large text sizes.

For SwiftUI starting points, read `references/swiftui-patterns.md`. For React Native or Flutter mappings, read `references/cross-platform.md`.

## Navigation: choose the right pattern

| Situation | Use |
|---|---|
| 2 to 5 top-level sections of equal weight | Tab bar at the bottom, each tab with its own navigation stack |
| Drilling into detail | Push onto a navigation stack (large title at root, inline title when pushed) |
| A self-contained task or a quick create/edit | Sheet, with Cancel on the leading side and Done/Save on the trailing side |
| Needs full attention, immersive (camera, media, a long flow) | Full-screen cover with an explicit close |
| Choose one of a few actions | Action sheet / confirmation dialog |
| Short explanation or a destructive confirm | Alert, 1 to 2 buttons, specific verbs |

Avoid: hamburger menus, bottom tabs that act as buttons, more than 5 tabs (use "More" or restructure), custom back buttons that break the edge-swipe, modal on top of modal on top of modal.

## Layout and spacing

- Respect **safe areas** (notch/Dynamic Island, home indicator). Let backgrounds extend under them; keep content inside.
- Use consistent horizontal margins (about 16 to 20 pt) and a simple spacing scale (4, 8, 12, 16, 24, 32). Don't invent a new value per screen.
- Group related things; separate unrelated things with space, not lines. One visual hierarchy: a clear title, a clear primary action, quieter everything else.
- Prefer **inset grouped lists and forms** for settings and data entry. Prefer lists over card grids unless content is visual (photos, products).
- Content must reflow. Never hard-code heights for text. Support wrapping and truncation deliberately.

## Type, color, icons

- Use **system text styles** (largeTitle, title, headline, body, subheadline, footnote, caption) so **Dynamic Type** works. Test at the largest accessibility sizes; layouts should stack vertically instead of clipping.
- Use **semantic/system colors** and materials so **dark mode** works for free. One accent color. Never convey meaning by color alone (add an icon or text).
- Use **SF Symbols** for icons (or well-built equivalents), matching weight to adjacent text. Label icon-only buttons for accessibility.
- Contrast: body text at least 4.5:1, large text and UI parts at least 3:1.

## Controls and input

- **Touch targets at least 44 x 44 pt**, with space between neighbors.
- One prominent filled button per screen for the primary action; secondary actions as plain or bordered. Button labels are verbs ("Save plant", "Send invite"), not "OK" or "Submit".
- Destructive actions: red role, confirm when irreversible, and offer undo when possible.
- Forms: right keyboard type, `textContentType` for autofill, sensible return key ("Next"/"Done"), keep the focused field visible above the keyboard, validate inline and explain how to fix errors, don't disable a submit button without saying why.
- Prefer native pickers, toggles, steppers and date pickers over custom ones.
- Support pull-to-refresh on remote lists, swipe actions on rows where natural, and search on long lists.

## Feedback and motion

- Show immediate response to taps. Show progress right away for anything that can take longer than 400 ms (button loading state, skeletons or placeholders for content areas); keep it proportionate rather than a blocking full-screen spinner.
- Haptics: sparingly, for meaningful confirmation (success, selection change), never on every tap.
- Animations are short and purposeful, with springs; honor **Reduce Motion**.
- Errors: say what happened and what to do next, in plain words, with a retry.

## Things that make an app feel like "a website in an app"

Hamburger menu; tiny text links as buttons; hover-style UI; web-style top nav bars; heavy shadows and gradients on every card; full-width bottom "floating" nav bars of custom design; custom scroll behavior; modals that can't be dismissed; identical padding everywhere with no hierarchy; text-heavy screens with no structure; desktop-width forms.

## When building from a vibe-coding prompt

If the request is vague ("make a habit tracker app"), don't ask ten questions. State your assumptions in a few lines (primary user, core action, 3 to 5 screens, tab structure), build, and invite changes. Ask only when the answer would change the whole structure.

## Output expectations

When you write code, include all states, accessibility labels on icon-only controls, and comments only where intent isn't obvious. After building, list any deliberate deviations from iOS conventions and why. If you haven't run the code, say so; never claim it compiles or looks right unless you actually checked.

Apple's Human Interface Guidelines and platform APIs change (for example, the iOS 26 design refresh). When a detail matters, tell the user to confirm against the current HIG at developer.apple.com/design.
