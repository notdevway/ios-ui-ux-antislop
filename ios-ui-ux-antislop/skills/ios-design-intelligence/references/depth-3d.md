# Depth and subtle 3D

Depth exists to explain hierarchy and interaction (what is on top, what can move), never to decorate.

## Elevation tokens

| Level | Use | Light mode | Dark mode |
|---|---|---|---|
| 0 | canvas | none | none |
| 1 | cards, grouped rows | hairline border + very soft shadow | `surface` one step lighter than canvas + hairline border |
| 2 | floating bars, popovers | contact shadow + ambient shadow | `elevated` step + top highlight edge |
| 3 | sheets, dialogs, dragged items | stronger ambient shadow | `elevated` + highlight, dim scrim behind |

Rules:
- **Natural shadows:** light comes from above. Combine a tight, low-opacity contact shadow with a larger, softer ambient one; shadow offset points down, never sideways. Tint shadows with the text color at low opacity, not pure black glow.
- **Dark mode:** shadows barely read, so express depth by lightening the surface and adding a subtle top-edge highlight. Do not add glows.
- Don't stack more than two elevation levels in one view region. Never put cards on cards on cards.

```swift
struct Elevation: ViewModifier {
    enum Level { case one, two, three }
    let level: Level
    @Environment(\.colorScheme) private var scheme
    @Environment(\.theme) private var theme
    @Environment(\.displayScale) private var scale

    func body(content: Content) -> some View {
        let (r1, y1, o1, r2, y2, o2): (CGFloat, CGFloat, Double, CGFloat, CGFloat, Double) = switch level {
            case .one:   (1, 1, 0.06, 6, 3, 0.05)
            case .two:   (2, 2, 0.08, 14, 8, 0.10)
            case .three: (3, 4, 0.10, 28, 16, 0.16)
        }
        let shadowOpacity = scheme == .dark ? 0.0 : 1.0
        content
            .shadow(color: theme.text.opacity(o1 * shadowOpacity), radius: r1, y: y1)
            .shadow(color: theme.text.opacity(o2 * shadowOpacity), radius: r2, y: y2)
    }
}
extension View { func elevation(_ level: Elevation.Level) -> some View { modifier(Elevation(level: level)) } }
```
In dark mode choose the surface token for the level (`surface` for 1, `elevated` for 2 and 3) instead of relying on shadows. Shadows on long scrolling lists are expensive; prefer borders there.

## Materials and layering

- Use system materials (`.regularMaterial`, `.thinMaterial`) only for bars and overlays that sit over scrolling content, to preserve context. One material layer per region.
- Fall back to solid surfaces when `accessibilityReduceTransparency` is on.
- Avoid heavy glassmorphism: stacks of translucent blurred cards hurt legibility and performance.

## Perspective and interactive depth

- Use perspective sparingly: a card flip, a stack of cards, a gentle tilt on press or drag.
- `rotation3DEffect(.degrees(angle), axis: (x: 0, y: 1, z: 0), perspective: 0.6)` with a modest perspective value; clamp interactive tilt (about 6 to 8 degrees) and spring back on release.
- Respect Reduce Motion: replace tilt/parallax with a simple scale or cross-fade.
- Don't drive tilt from device motion unless the interaction is the product; it costs battery and surprises people.
- Depth transitions: shared-element transitions (`matchedGeometryEffect`, or `.navigationTransition(.zoom(sourceID:in:))` on iOS 18) communicate where content comes from. Prefer them to decorative parallax.

## Material differentiation

Use at most three surface kinds: flat canvas, raised surface, overlay. Differentiate with tone and edge, not with textures or heavy gradients. Pressed state lowers elevation (shadow shrinks, scale 0.98, same as full-width buttons) to feel physical.

## Don'ts

Floating cards everywhere, large soft colored shadows ("glow"), parallax on every scroll, exaggerated tilt, drop shadows on text, three different shadow styles on one screen.
