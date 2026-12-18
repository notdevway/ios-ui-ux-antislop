# Animation system

This file is the **single source of truth** for motion numbers and rules. `text-animations.md` and `motion-patterns.md` refer to these tokens instead of restating them.

## 1. Every animation must earn its place

An animation is allowed only if it does one of these jobs:

| Job | Example |
|---|---|
| **Orient** | a sheet rising from its source, a shared element zooming to detail |
| **Confirm** | a button press, a toggle settling, a checkmark after a *verified* success |
| **Guide attention** | a new item highlighting once, an error field shaking once |
| **Express** | one brand moment (splash, empty-state flourish), at most once per session |
| **Wait** | indeterminate or determinate progress |

Test: "What would be lost if this didn't animate?" If the answer is "nothing", delete it. Animate state changes the user caused, not ambient decoration. No more than one attention-grabbing animation on screen at a time. Never loop decoratively; loops are only for waiting states and stop when the wait ends.

## 2. Tokens

```swift
import SwiftUI

enum Motion {
    // Durations (seconds)
    static let instant = 0.10     // color/opacity ticks
    static let micro = 0.18       // press, toggles, icon swaps
    static let standard = 0.30    // most UI changes, small movement
    static let emphasized = 0.45  // larger movement, sheets, hero changes
    // Nothing interactive should exceed ~0.6 s; ambient/loading loops are the exception.

    // Curves
    static let press = Animation.snappy(duration: micro)
    static let standardSpring = Animation.smooth(duration: standard)
    static let emphasizedSpring = Animation.smooth(duration: emphasized)
    static let celebratory = Animation.bouncy(duration: emphasized)   // rare: success moments only
    static let enter = Animation.easeOut(duration: standard)          // fades/moves in
    static let exit = Animation.easeIn(duration: standard * 0.7)      // exits are ~30% faster

    // Stagger (see rule 5)
    static let wordStep = 0.05
    static let letterStep = 0.02
    static let maxStaggerSpread = 0.6
}
```

## 3. Rules

1. **Consistent easing.** Springs (`smooth`, `snappy`) for things users touch or that move physically. `easeOut` for entrances, `easeIn` for exits. `linear` only for progress and looping spinners. Don't mix many curves on one screen.
2. **Entrance and exit.** Every element that animates in must also leave coherently: reverse the same property, shorter (about 0.7x). Don't pop out after a graceful entrance, and don't leave transitions half-finished when state changes mid-animation (springs retarget with velocity preserved; prefer them for interruptible UI).
3. **Direction means something.** Things move from where they came from and back there. Don't slide in from random edges.
4. **Distance is small.** Typical offsets 8 to 24 pt. Larger travel only for sheets and full-screen transitions.
5. **Stagger is capped.** Use `staggerDelays(count, step, maxSpread)`: the total spread never exceeds `maxStaggerSpread` (0.6 s), no matter how many items. First item starts immediately. Don't stagger lists longer than about 8 items; reveal the rest instantly.
6. **Don't block.** Animations never delay input or content. Users can interact during a transition, and content that matters is readable immediately or within the first stagger beat.
7. **Once.** Entrance animations play when content first appears, not on every scroll back or tab switch.

## 4. Reduced motion (required)

Read `@Environment(\.accessibilityReduceMotion)`. When on:

| Normal | Reduced |
|---|---|
| Slide, scale, parallax, tilt, 3D | Cross-fade (about 0.15 s) or no animation |
| Stagger, typewriter, scramble, letter effects | Show final text immediately |
| Looping shimmer / pulse | Static placeholder or slow opacity change |
| Springy bounce | Plain ease or none |
| Auto-playing rotating words | Show the first (or all) statically |

Keep **information** intact: reduced motion removes movement, not meaning. A helper:

```swift
private struct MotionAware<V: Equatable>: ViewModifier {
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    let animation: Animation
    let reduced: Animation?
    let value: V
    func body(content: Content) -> some View {
        content.animation(reduceMotion ? reduced : animation, value: value)
    }
}
extension View {
    func motion<V: Equatable>(_ animation: Animation, reduced: Animation? = .easeInOut(duration: 0.15), value: V) -> some View {
        modifier(MotionAware(animation: animation, reduced: reduced, value: value))
    }
}
```
Also consider Low Power Mode (`ProcessInfo.processInfo.isLowPowerModeEnabled`): drop ambient loops and heavy effects.

## 5. Performance

- Cheap to animate: `opacity`, `offset`, `scaleEffect`, `rotationEffect`, `rotation3DEffect`, color changes. These are render-level and rarely force layout.
- Expensive: animating frame/size of large view trees, `blur` radius, big `shadow` radius on many views, `mask` on large areas, re-laying out long text every frame, `GeometryReader` churn.
- Don't run `TimelineView(.animation)` for things that finished or are off-screen; pause it when done.
- Cancel tasks that drive animation when the view disappears (`.task` does this automatically; manual `Task {}` does not).
- Use `.drawingGroup()` only after measuring; it can hurt.
- Measure on a real device with Instruments (the Animation Hitches template). Don't claim "smooth" without measuring.

## 6. Choosing an effect

| Context | Use | Avoid |
|---|---|---|
| Button press | scale 0.97 (small targets) or 0.98 (full-width buttons) + subtle opacity, `Motion.press`, light haptic | bouncy, long, glowing |
| Screen push/pop | system transition | custom push that breaks swipe-back |
| Open detail from a card/thumbnail | shared element / zoom transition | fade-only from nowhere |
| New list item | insert with `Motion.standardSpring` and a single highlight | staggering the whole list every time |
| Numeric value changes | `.contentTransition(.numericText())` | counting up on every refresh |
| Hero headline on first launch | one text effect from `text-animations.md` | combining several |
| Loading | system progress, skeleton, determinate bar tied to real progress | fake progress bars |
| Success after verified result | checkmark draw + haptic, once | confetti on every action |
| Error | one short shake or color/icon change + message | repeated shaking, red flashing |

## 7. Review checklist for any animation

- [ ] Has a job from section 1.
- [ ] Uses `Motion` tokens, consistent curve, correct entrance and exit.
- [ ] Respects Reduce Motion with an equivalent non-moving result.
- [ ] Doesn't delay or block interaction; interruptible.
- [ ] VoiceOver gets the final content immediately (see `accessibility.md`).
- [ ] Cheap properties only; stops when finished or off-screen.
