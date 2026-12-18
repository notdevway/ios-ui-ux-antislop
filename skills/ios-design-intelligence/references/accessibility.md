# Accessibility

Treat these as requirements, not polish. Test with VoiceOver, the largest Dynamic Type sizes, Reduce Motion, Reduce Transparency, Increase Contrast and Bold Text on a device or at least in the simulator, and say which you actually ran.

## Dynamic Type

- Use text styles; for custom fonts use `Font.custom(_, size:, relativeTo:)`. Use `@ScaledMetric` for icon sizes and spacing tied to text.
- At accessibility sizes (`dynamicTypeSize.isAccessibilitySize`) stack horizontal layouts vertically (`ViewThatFits`, or switch `HStack` to `VStack`). Nothing clips or truncates essential text; buttons grow in height.
- Don't cap scaling globally. If a specific element must be capped, use `.dynamicTypeSize(...DynamicTypeSize.xxxLarge)` on that element only.

## VoiceOver

- Every control has a label that matches its visible text (this also helps Voice Control). Icon-only buttons need `.accessibilityLabel`. Decorative images: `.accessibilityHidden(true)`.
- State via traits and values: `.isSelected`, `.isButton`, `.isHeader` (for section titles), `accessibilityValue` for progress/sliders/counts.
- Group content that forms one idea (`.accessibilityElement(children: .combine)`) and order logically (`.accessibilitySortPriority`). Cards with multiple actions: expose actions via `.accessibilityAction(named:)`.
- **Hidden gestures need alternatives:** swipe actions, drag-to-dismiss, long-press menus and custom gestures each need an equivalent control or accessibility action.
- **Announce async results:** `AccessibilityNotification.Announcement("Payment confirmed").post()` (iOS 17) for success, errors, and "loading finished". Move focus to the first invalid field after a failed submit with `@AccessibilityFocusState`.
- **Animated text:** expose the final text immediately and hide animated fragments (see `text-animations.md`).
- Custom controls built from shapes/gestures must expose role, label, value and actions.

## Color and contrast

- Text at least 4.5:1 (3:1 for large text); non-text boundaries needed to use a control at least 3:1. `scripts/contrast_check.py` verifies theme tokens; re-check anything with opacity or overlays.
- Never rely on color alone (status = color + icon + text). Respect `accessibilityDifferentiateWithoutColor`.
- `colorSchemeContrast == .increased`: use stronger borders and remove translucency.

## Motion and transparency

- `accessibilityReduceMotion`: follow the table in `animation-system.md`. No auto-playing loops without a pause; nothing flashes more than three times per second.
- `accessibilityReduceTransparency`: swap materials for solid surfaces.

## Touch and input

- 44 x 44 pt minimum targets with spacing; whole-row tap targets for list rows.
- Don't require precise or timed gestures. Provide enough time; offer Undo instead of short-lived confirmations where possible.
- Forms: associate labels, give error text in the accessibility tree, support keyboard navigation and password managers, never block paste.
- Haptics and sound are supplements, never the only feedback.

## Testing checklist

- [ ] VoiceOver: can complete each key task eyes-closed; focus order and labels sensible.
- [ ] Largest accessibility text size: no clipping, no overlap, buttons usable.
- [ ] Reduce Motion on: no slide/zoom/parallax; final content visible instantly.
- [ ] Reduce Transparency and Increase Contrast on: still legible.
- [ ] Voice Control: visible labels are speakable and unique.
- [ ] Dark and light themes pass the contrast script.
