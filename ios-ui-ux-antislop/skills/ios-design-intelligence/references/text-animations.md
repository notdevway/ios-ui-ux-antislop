# Text animations

A catalog, not a to-do list. Use **at most one** text effect per screen, only on content that deserves emphasis (a hero headline, a key number, a status change). Body copy, labels and anything the user needs to read quickly are never animated. Numbers (durations, stagger) come from `animation-system.md`.

No "supplied Text Animations reference" existed when this was written, so this catalog was built from scratch. If you have a reference, merge it here and keep the rules below.

## Selection guide

| Effect | Good for | Avoid when | Reduced motion |
|---|---|---|---|
| Word stagger | hero headline, onboarding title | long text, repeated screens | show instantly |
| Letter stagger | one short word or wordmark | wrapping text, Dynamic Type heavy UIs | show instantly |
| Typewriter | assistant/AI replies, terminal-like moments | anything users must read fast | show instantly |
| Scramble decode | status reveals, codes, tech-flavored titles | multilingual body text, long strings | show instantly |
| Mask rise | headlines, section titles | many lines | fade |
| Gradient flow | a single "working" or premium moment | default styling, long text | static gradient |
| Scroll reveal | long editorial pages | short screens, lists that reload | opacity only / none |
| Number count-up | dashboards, totals, stats | values that refresh often, money being charged | show final value |
| Rotating words | one tagline | critical info | show first word / all words |
| Outline to fill | logo moments | body text | show filled |
| 3D extrusion | wordmark, celebratory title | any readable text size under about 28 pt | flat text |
| Marker highlight | drawing attention to one phrase once | several highlights per screen | static highlight |

## Rules for all of them

1. **Layout never shifts.** Reserve the final size: render the final text invisibly for layout, or animate attributes (opacity, color) on the full string rather than growing it.
2. **VoiceOver reads the final text at once.** Set `.accessibilityLabel(finalText)` and hide animated copies/pieces (`accessibilityHidden(true)`) so it never reads partial text or random glyphs.
3. **Grapheme-safe.** Operate on `Character` (Swift `Character` is a grapheme cluster), never on bytes or UTF-16 units. Emoji and combining accents must not split. Locale-sensitive scripts (Arabic, Indic) shape across characters, so don't use per-letter effects there; use word- or line-level effects.
4. **Dynamic Type safe.** Effects must work with wrapped, scaled text.
5. **Finish and stop.** Drive effects with a clock that pauses when done; never leave a `TimelineView` running.
6. **Exact end state.** At progress 1 the text/number equals the real value exactly (tested in `tests/algorithms.test.mjs`).

## Shared helpers (Swift port of the tested reference algorithms)

```swift
import SwiftUI

enum MotionMath {
    static func clamp01(_ t: Double) -> Double { min(1, max(0, t)) }
    static func easeOutCubic(_ t: Double) -> Double { 1 - pow(1 - clamp01(t), 3) }

    static func staggerDelays(count: Int, step: Double, maxSpread: Double) -> [Double] {
        guard count > 0 else { return [] }
        guard count > 1 else { return [0] }
        let effective = min(step, maxSpread / Double(count - 1))
        return (0..<count).map { Double($0) * effective }
    }
    static func countUp(from: Double, to: Double, t: Double) -> Double {
        t >= 1 ? to : from + (to - from) * easeOutCubic(t)
    }
}

/// Supplies progress 0...1 over `duration`, pauses when finished, and shows the end state under Reduce Motion.
struct TimedProgress<Content: View>: View {
    let duration: Double
    var delay: Double = 0
    @ViewBuilder var content: (Double) -> Content

    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var start = Date()
    @State private var finished = false

    var body: some View {
        if reduceMotion {
            content(1)
        } else {
            TimelineView(.animation(paused: finished)) { ctx in
                content(MotionMath.clamp01((ctx.date.timeIntervalSince(start) - delay) / duration))
            }
            .task {
                try? await Task.sleep(for: .seconds(delay + duration + 0.1))
                finished = true
            }
        }
    }
}
```
Replay by changing the view's `.id(...)`.

## Word stagger (wrap-safe, no layout shift)

Animating colors of one `AttributedString` keeps wrapping, kerning and Dynamic Type intact (unlike an `HStack` of `Text` views).

```swift
struct WordStagger: View {
    let text: String
    var foreground: Color = .primary
    var fade: Double = Motion.standard

    var body: some View {
        let words = text.split(separator: " ", omittingEmptySubsequences: true).map(String.init)
        let delays = MotionMath.staggerDelays(count: words.count, step: Motion.wordStep, maxSpread: Motion.maxStaggerSpread)
        TimedProgress(duration: (delays.last ?? 0) + fade) { t in
            let elapsed = t * ((delays.last ?? 0) + fade)
            Text(attributed(words, delays, elapsed))
        }
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(text)
    }

    private func attributed(_ words: [String], _ delays: [Double], _ elapsed: Double) -> AttributedString {
        var out = AttributedString()
        for (i, word) in words.enumerated() {
            var piece = AttributedString(i == words.count - 1 ? word : word + " ")
            let p = MotionMath.easeOutCubic(MotionMath.clamp01((elapsed - delays[i]) / fade))
            piece.foregroundColor = foreground.opacity(p)
            out += piece
        }
        return out
    }
}
```
Letter stagger is the same with `Character`s and `Motion.letterStep`; keep it to one short line.

## Typewriter (no reflow)

```swift
struct Typewriter: View {
    let text: String
    var charactersPerSecond = 40.0
    var body: some View {
        let chars = Array(text)
        TimedProgress(duration: Double(chars.count) / charactersPerSecond) { t in
            let shown = Int(Double(chars.count) * t)
            let s = AttributedString(String(chars.prefix(shown)))
            var rest = AttributedString(String(chars.dropFirst(shown)))
            rest.foregroundColor = .clear          // keeps final layout, no reflow
            Text(s + rest)
        }
        .accessibilityElement(children: .ignore)
        .accessibilityLabel(text)
    }
}
```
For streamed (real) AI output, don't fake typing over text that has already arrived; append as it arrives and let layout grow naturally.

## Scramble decode

```swift
func scrambled<G: RandomNumberGenerator>(_ target: String, progress: Double, using rng: inout G,
                                         charset: [Character] = Array("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")) -> String {
    let chars = Array(target)
    let revealed = progress >= 1 ? chars.count : Int(MotionMath.clamp01(progress) * Double(chars.count))
    return String(chars.enumerated().map { i, c in
        (i < revealed || c.isWhitespace) ? c : charset.randomElement(using: &rng)!
    })
}
```
Overlay the scrambled text on an invisible copy of the final text (`Text(final).hidden()`) so width doesn't jump, use a monospaced font for codes, and use `.accessibilityLabel(final)`. Update glyphs at a lower rate (about 20 to 30 fps) so it reads as intentional.

## Mask rise

```swift
struct MaskRise: View {
    let text: String
    @State private var shown = false
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    var body: some View {
        Text(text).hidden()                                  // reserves layout
            .overlay(alignment: .topLeading) {
                if shown {
                    Text(text).transition(reduceMotion ? .opacity : .move(edge: .bottom))
                }
            }
            .clipped()
            .onAppear { withAnimation(reduceMotion ? .easeOut(duration: Motion.micro) : Motion.emphasizedSpring) { shown = true } }
            .accessibilityElement(children: .ignore)
            .accessibilityLabel(text)
    }
}
```
Under Reduce Motion it cross-fades instead of rising.

## Number count-up and numeric change

For values that change while the user watches, prefer the system roll: `Text(value, format: .number).contentTransition(.numericText(value: value)).monospacedDigit()` inside `withAnimation(Motion.standardSpring) { value = new }`. For a one-time stat reveal use `TimedProgress` with `MotionMath.countUp`, formatted with `.monospacedDigit()`, and give VoiceOver the final value (`.accessibilityValue`). Never count-up an amount the user is about to be charged.

## Scroll reveal (iOS 17)

```swift
Text("Section title")
    .scrollTransition(.animated(Motion.standardSpring)) { content, phase in
        content.opacity(phase.isIdentity ? 1 : 0).offset(y: phase.isIdentity ? 0 : 16)
    }
```
Use on a few editorial blocks, not on every row of a list.

## Rotating words

```swift
struct RotatingWord: View {
    let prefix: String
    let words: [String]
    @State private var index = 0
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    var body: some View {
        HStack(spacing: 6) {
            Text(prefix)
            Text(words[index])
                .id(index)
                .transition(reduceMotion ? .opacity : .move(edge: .bottom).combined(with: .opacity))
        }
        .clipped()
        .accessibilityElement(children: .ignore)
        .accessibilityLabel("\(prefix) \(words.joined(separator: ", "))")
        .task {
            guard !reduceMotion, words.count > 1 else { return }
            while !Task.isCancelled {
                try? await Task.sleep(for: .seconds(2.2))
                withAnimation(Motion.emphasizedSpring) { index = (index + 1) % words.count }
            }
        }
    }
}
```
Give the longest word's width to the container to avoid jitter, and keep rotation to one place on the screen.

## Gradient flow, outline-to-fill, 3D extrusion, marker highlight

- **Gradient flow:** fill text with a `LinearGradient` and shift `startPoint`/`endPoint` from a `TimelineView`. Reserve for a single "working" or premium moment; use two close tones from the theme, not a rainbow. Static gradient under Reduce Motion. For loading placeholders prefer `.redacted(reason: .placeholder)`.
- **Outline to fill:** SwiftUI's `Text` has **no native stroke**. Honest options: (a) a color transition from a low-contrast tone to full text color (simple, accessible); (b) outline via Core Text glyph paths drawn in a `Canvas` (advanced, headline only). Don't fake an outline with eight offset copies in production; it looks rough and costs more.
- **3D extrusion:** stack offset copies of the text in darker steps behind the front copy, hidden from accessibility (`accessibilityHidden(true)`). Use only on large display text (a wordmark or celebratory title), never on readable body sizes.
- **Marker highlight:** animate the width of a rounded rectangle (`theme.accent.opacity(0.25)`) behind a single phrase with `scaleEffect(x:anchor: .leading)`. The highlight is a bounding box, so use it on single-line phrases.

## Verification status

Tested (Node): stagger spread cap, grapheme-safe typewriter prefix, scramble invariants, count-up endpoints and monotonicity, exit shorter than enter. Not verified: the Swift ports (not compiled), real frame rates, VoiceOver behavior on device. Check these before shipping.
