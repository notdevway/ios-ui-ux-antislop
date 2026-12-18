# Icon system

Goal: icons that read as one family, align optically with text, and respond to state.

## Choose one family and stay in it

- **Default: SF Symbols** through the system API (`Image(systemName:)`). Free to use inside Apple-platform apps, scales with Dynamic Type, adapts to weight, supports effects and localization. Use them via the API; don't extract or redistribute the glyphs, and don't use them as your app icon or logo. Check Apple's current SF Symbols license terms.
- If you need custom icons, draw them as a **set** to one grid and stroke spec (below) and use them only where SF Symbols has no good match. Never mix two third-party icon libraries, and never use emoji as icons.
- Third-party open icon sets: confirm the license (and attribution requirements) in the set's own repository before bundling.

## Spec for custom icons

- 24 x 24 pt grid, 2 pt live-area padding, stroke 1.5 to 2 pt (same for every icon), round caps and joins, consistent corner radius, optical (not mathematical) centering. Circles overshoot the keyline slightly; squares sit slightly smaller.
- Outline for inactive, filled variant for selected (tab bars use the `.fill` variant automatically for the selected tab).
- Don't put text inside icons. Avoid more than two details per icon at 20 pt.

## Sizing and alignment

- Sizes: 17 (inline with body), 20 to 22 (toolbar), 24 to 28 (list leading, prominent), larger only for illustration. Pick from the scale.
- Match weight to adjacent text: let the symbol inherit the text's font (`Label("Save", systemImage: "square.and.arrow.down")`) or set `.font(.body.weight(.semibold))`. Use `.imageScale(.medium)` rather than fixed frames.
- The **hit area** is 44 x 44 pt even when the glyph is 22. Use `.frame(minWidth: 44, minHeight: 44).contentShape(Rectangle())`.
- Align with text baselines or centers consistently; in rows, give leading icons a fixed-width frame so titles line up.
- Rendering modes: monochrome by default (`theme.text`/`textSecondary`/`accent`); hierarchical for emphasis; palette or multicolor only for a few illustrative uses.

## A registry keeps families consistent

```swift
struct AppIcon: Hashable, Sendable {
    let outline: String
    let filled: String
    static let home = AppIcon(outline: "house", filled: "house.fill")
    static let search = AppIcon(outline: "magnifyingglass", filled: "magnifyingglass")
    static let bag = AppIcon(outline: "bag", filled: "bag.fill")
    static let profile = AppIcon(outline: "person", filled: "person.fill")
}

struct IconButton: View {
    let icon: AppIcon
    let label: String                 // required for VoiceOver and tooltips
    var isSelected = false
    var isLoading = false
    let action: () -> Void
    @Environment(\.theme) private var theme
    @Environment(\.isEnabled) private var isEnabled

    var body: some View {
        Button(action: action) {
            ZStack {
                Image(systemName: isSelected ? icon.filled : icon.outline)
                    .opacity(isLoading ? 0 : 1)
                if isLoading { ProgressView().controlSize(.small) }   // same footprint, no layout shift
            }
            .font(.system(.title3, weight: .regular))
            .foregroundStyle(isEnabled ? (isSelected ? theme.accent : theme.text) : theme.textSecondary.opacity(0.5))
            .frame(minWidth: 44, minHeight: 44)
            .contentShape(Rectangle())
        }
        .buttonStyle(PressableButtonStyle())
        .disabled(isLoading)
        .accessibilityLabel(label)
        .accessibilityAddTraits(isSelected ? .isSelected : [])
    }
}
```
(`PressableButtonStyle` is in `button-system.md`.)

## States

| State | Visual | Behavior |
|---|---|---|
| Inactive | outline, `text` or `textSecondary` | tappable |
| Active/selected | filled variant, `accent` | trait `.isSelected` |
| Pressed | scale 0.97 and opacity 0.85 (`PressableButtonStyle`) | immediate |
| Disabled | reduced opacity, not tappable | explain why nearby if non-obvious |
| Loading | glyph replaced by a small `ProgressView` in the same frame | taps ignored; resolves to success or error |
| Success/Error | symbol swaps (checkmark / exclamation) with one effect | only after a real result |
| Badge | count or dot, outside the glyph, never the only signal | include count in the accessibility label |

## Animated icons (purposeful only)

- State swap: `Image(systemName: isOn ? "heart.fill" : "heart").contentTransition(.symbolEffect(.replace))`.
- One-shot response: `.symbolEffect(.bounce, value: tapCount)`.
- Waiting: `.symbolEffect(.pulse, isActive: isLoading)`.
- Custom drawn mark: animate `trim` of a stroked `Shape`.

```swift
struct CheckmarkShape: Shape {
    func path(in rect: CGRect) -> Path {
        var p = Path()
        p.move(to: CGPoint(x: rect.minX + rect.width * 0.18, y: rect.minY + rect.height * 0.54))
        p.addLine(to: CGPoint(x: rect.minX + rect.width * 0.42, y: rect.minY + rect.height * 0.76))
        p.addLine(to: CGPoint(x: rect.minX + rect.width * 0.82, y: rect.minY + rect.height * 0.28))
        return p
    }
}

struct AnimatedCheckmark: View {
    var size: CGFloat = 28
    var color: Color
    @State private var progress: CGFloat = 0
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    var body: some View {
        CheckmarkShape()
            .trim(from: 0, to: progress)
            .stroke(color, style: StrokeStyle(lineWidth: size / 9, lineCap: .round, lineJoin: .round))
            .frame(width: size, height: size)
            .onAppear { withAnimation(reduceMotion ? nil : .easeOut(duration: Motion.standard)) { progress = 1 } }
            .accessibilityHidden(true)      // the surrounding text says "Payment confirmed" etc.
    }
}
```
Show it only when the operation it represents has actually succeeded.

## Don'ts

Emoji as icons; mixed stroke weights; filled and outline icons mixed in one row without meaning; decorative icons beside every label; icon-only buttons without accessibility labels; looping icon animations after a task ends.
