# Motion patterns: transitions, gestures, micro-interactions, loading

Uses the tokens and rules in `animation-system.md`. Text effects live in `text-animations.md`.

## Page transitions

- **Default to the system.** `NavigationStack` push/pop and sheets give correct timing, interruptible swipe-back and accessibility for free. Don't replace them with custom slides.
- **Shared-element transitions** explain where content came from. SwiftUI options: `matchedGeometryEffect` inside one view hierarchy, or on iOS 18 `.matchedTransitionSource(id:in:)` with `.navigationTransition(.zoom(sourceID:in:))` for push navigation. Check availability against your minimum iOS version and fall back to the standard push.
- **Sheets:** use detents (`.presentationDetents([.medium, .large])`) and a drag indicator for resizable ones. Block interactive dismissal only while work or unsaved changes would be lost (`.interactiveDismissDisabled(hasChanges)`), and then offer a clear way out.
- **Tab switches:** no animation or a quick cross-fade. Preserve each tab's state.
- Under Reduce Motion, replace movement and zoom with a cross-fade.

## Interactive (gesture-driven) transitions

Rules: the view follows the finger 1:1, the decision uses velocity as well as distance, release animates with a spring that carries the gesture's velocity, and the gesture is cancellable.

```swift
struct DismissibleCard<Content: View>: View {
    let onDismiss: () -> Void
    @ViewBuilder var content: Content
    @State private var dy: CGFloat = 0
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    var body: some View {
        content
            .offset(y: max(0, dy))
            .gesture(
                DragGesture()
                    .onChanged { dy = $0.translation.height }
                    .onEnded { value in
                        if value.translation.height > 160 || value.predictedEndTranslation.height > 320 {
                            onDismiss()
                        } else {
                            withAnimation(reduceMotion ? nil : Motion.emphasizedSpring) { dy = 0 }
                        }
                    }
            )
            // VoiceOver and Switch Control users can't drag, so always provide an equivalent.
            .accessibilityAction(named: "Dismiss") { onDismiss() }
    }
}
```
Use it on non-scrolling containers (or `simultaneousGesture`) to avoid fighting a `ScrollView`. Always also provide a visible Close or Done control.

## Parallax and scroll-linked motion

- Reserve for one hero image or header per screen. Factor 0.3 to 0.5 of scroll speed; no parallax on text.
- Implement with `.scrollTransition` or `.visualEffect { content, proxy in ... }` reading the scroll position, not with per-frame `GeometryReader` state writes.
- Disable under Reduce Motion (static layout).
- Never use parallax to reveal essential controls or content.

## Springs and gesture motion

- Use `Motion.standardSpring`/`press` for UI, `Motion.celebratory` (bouncy) only for rare positive moments. Avoid bounce on anything the user repeats often.
- Springs retarget smoothly when interrupted; prefer them for toggles, drag release and anything the user can reverse mid-flight.
- Rubber-band at scroll or drag limits (reduced translation past the edge) rather than hard stops.

## Micro-interactions

| Interaction | Response | Notes |
|---|---|---|
| Button press | scale 0.97 to 0.98 and opacity 0.85 to 0.9 (smaller targets get the stronger scale), light haptic on commit | `PressableButtonStyle` in `button-system.md` |
| Toggle | system toggle, haptic on change | custom toggles need the same accessibility traits |
| Selecting a tab/segment | icon fill + short spring | `.sensoryFeedback(.selection, trigger:)` |
| Adding to cart / favoriting | icon swap with `.contentTransition(.symbolEffect(.replace))` + one bounce | one-shot |
| Field error | message appears, field border changes to `error`, optional single 6 pt horizontal shake | announce the error to VoiceOver |
| Pull to refresh | system `.refreshable` | don't build a custom spinner |
| Copy to clipboard | label swaps to "Copied" for about 1.5 s | announce it |
| Success after verified result | `AnimatedCheckmark` (`icon-system.md`) + `.sensoryFeedback(.success, ...)` | only after confirmation |

SF Symbol effects (iOS 17): `.symbolEffect(.bounce, value: trigger)` for a one-shot response, `.symbolEffect(.pulse)` for a waiting state, `.symbolEffect(.variableColor.iterative)` for progress-like feedback. Gate looping effects on a real state (`isActive:`) and stop them when the state ends.

Haptics: `.sensoryFeedback(.success | .error | .warning | .selection | .impact, trigger: value)`. They are accents, never the only feedback.

## Loading animations

- **Indeterminate** (unknown duration): system `ProgressView()`, shown right away (see `processing-states.md`).
- **Determinate** (known progress): `ProgressView(value:total:)` driven by *real* progress (bytes uploaded, steps finished). Never animate a bar toward 90% on a timer to look busy.
- **Content placeholders:** `.redacted(reason: .placeholder)` with the real layout, plus an optional slow shimmer that stops under Reduce Motion. Replace in place when data arrives so nothing jumps.
- **Long waits (over about 10 s):** say what is happening and offer Cancel; for background work show persistent status elsewhere (a row, a banner) instead of blocking the screen.
- Never put a looping animation on screen after the operation has finished or failed.
