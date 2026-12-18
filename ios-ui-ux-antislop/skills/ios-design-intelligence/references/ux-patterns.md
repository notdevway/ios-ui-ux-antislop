# UX patterns

Avoids repeating the sibling skills. Where a pattern is already covered, this file only points to it and adds the design-intelligence rules.

| Pattern | Primary source | Added here |
|---|---|---|
| Navigation (tabs, push, sheets) | `ios-ui-build` | token-based styling of bars and large titles |
| Onboarding, permissions, paywall, account deletion, settings, search, checkout flow | `ios-flows` | visual direction, honest states |
| Forms | `ios-ui-build` | validation timing and error design (below) |
| Login/signup | `authentication-ux.md` | |
| Payments | `checkout-ux.md` | |
| Profile, messaging, bottom sheets, swipe, pull-to-refresh, empty/error states, confirmations | **this file** | |

## Profile

- Identity first: avatar (with a real fallback: initials in a tonal circle), name in the display serif, one line of supporting info. Stats, if any, as tabular serif numerals under hairline rules, not a row of colorful tiles.
- Editing opens a sheet or pushed form with Cancel/Save; Save is real and shows its progress. Photo changes use `PhotosPicker` and show upload progress; failure keeps the old photo.
- Sign out and Delete account live in Settings > Account, not on the profile header; destructive items are separated and confirmed.

## Messaging

- Bubbles: tonal fills from tokens (`surface` for received, `accent` with `onAccent` for sent), one corner radius token with the tail corner tighter, max width about 75% of the screen. Group consecutive messages from one sender; show time on tap or at gaps.
- **Delivery states are real:** sending (clock/spinner), sent, delivered/read (if the backend reports it), failed (red icon + "Tap to retry"). A message never shows as sent before the server accepted it. Failed messages persist locally and can be retried or deleted.
- Composer: multiline field growing to about 5 lines, Send disabled for empty text, keyboard stays up after sending, scroll to the newest message only if the user is already near the bottom (otherwise show a "New messages" pill).
- Typing indicators and read receipts only if the backend supplies them; never fake "typing...".
- Inverted/anchored scrolling, preserved scroll position on prepend, VoiceOver reads sender, text, time and status per message (`accessibilityElement(children: .combine)` with a composed label).

## Bottom sheets

- Use for a focused sub-task; detents `.medium` and `.large`, drag indicator for resizable sheets, grabber hidden for fixed.
- Content behind remains visible at `.medium` (no heavy dim) unless modal focus is needed.
- Dismiss paths: swipe, Cancel/Done, tap outside (when safe). If there are unsaved changes, use `.interactiveDismissDisabled(hasChanges)` and offer "Discard changes?" instead of silently blocking.
- One sheet at a time; don't launch a sheet from a sheet except a short confirmation.

## Modals and alerts

- Alerts for short, decision-forcing messages with specific buttons ("Delete", "Keep"), never "OK" for choices. Full-screen covers for immersive tasks with an explicit close.
- Use confirmation dialogs for destructive choices only when undo isn't possible.

## Swipe interactions

- Swipe actions on rows (`.swipeActions`): at most 2 or 3, destructive on the trailing edge, with icons and labels. Every swipe action must also be reachable another way (long press menu, detail screen, or VoiceOver custom action) because swiping is hidden and not accessible by default.
- Full-swipe destructive actions need Undo (toast/snackbar for several seconds) or a confirm step.

## Pull to refresh

- Use `.refreshable { await model.load() }`. The async closure must really finish when loading finishes. Keep old content visible during refresh; on failure show a non-blocking message and keep the data.

## Empty states

- Say what this place is for, why it's empty, and the next action (button). Original, quiet illustration or a large serif glyph/number; no stock clip art, no jokes that hide the next step.
- Distinguish "nothing yet" from "no results for your filter" (offer Clear filters) from "can't load" (offer Retry).

## Error states

- Plain cause + next step + preserved user work. Inline for field errors, banner for recoverable background problems, full-screen only when the screen can't function. Never blame the user; never show codes.

## Forms (validation design)

- Labels persist (no placeholder-as-label). Group related fields with section headers. Errors appear on exit/submit, in `error` color with an icon, with one sentence on how to fix. Keep the submit button enabled and explain on tap, or disable it with a visible reason.
- Keyboard: correct types, `submitLabel`, focus moves to next field, the focused field is never hidden, `ScrollView` + `scrollDismissesKeyboard(.interactively)`.

## Confirmation dialogs

- Title states the consequence ("Delete 'Fern'?"), message states permanence, buttons use verbs. Destructive button red and not the default/cancel position.

## Onboarding, search, settings (design layer only)

Structure and policy are in `ios-flows`. Apply the visual language: a confident serif headline per step, one illustration style or none, the primary button pinned above the home indicator, progress shown as a quiet step indicator, and no more than one text animation (`text-animations.md`). Search: a clear empty-focus state with recents; results update as the user types (debounced) with a loading indicator after the delay threshold. Settings: grouped rows, values shown on the right, toggles take effect immediately with `SyncedToggle` if they sync.

## Accessibility is part of each pattern

See `accessibility.md`. Every pattern above needs labels, order, Dynamic Type behavior and a non-gesture alternative.
