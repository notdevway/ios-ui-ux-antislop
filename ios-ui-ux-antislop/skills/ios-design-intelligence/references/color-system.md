# Color system

Every color has a job. Define roles, not hues, then fill the roles per theme.

## Roles

| Token | Job |
|---|---|
| `background` | app canvas |
| `surface` | cards, grouped rows |
| `elevated` | sheets, popovers, floating controls |
| `border` | decorative hairlines and dividers (may be low contrast) |
| `borderStrong` | boundaries a user must perceive: input outlines, unselected controls (3:1 against background) |
| `text` | primary text |
| `textSecondary` | supporting text (still 4.5:1) |
| `accent` | the one brand/action color: primary button, selection, links |
| `onAccent` | content placed on a filled accent |
| `success`, `warning`, `error` | semantic status; always paired with an icon or text |

Rules: one accent; semantic colors only for status; no color is used for meaning alone; gradients only when they communicate something (a progress sweep, a deliberate hero) and never as default decoration; no glow or neon.

## Verified presets

`themes/paper-and-ink.json` (warm vintage-modern, oxblood accent) and `themes/midnight-library.json` (cool ink, brass accent). Both pass the pairs checked by `scripts/contrast_check.py` in light and dark: text 7:1 on background, other text 4.5:1, accent text 4.5:1, label on accent 4.5:1, status text 4.5:1, strong borders 3:1.

Run the check on any theme you create or edit:
```bash
python3 scripts/contrast_check.py path/to/your-theme.json
```
A custom theme just needs the same keys under `light` and `dark`.

## Implementation (SwiftUI)

```swift
import SwiftUI
import UIKit

extension UIColor {
    convenience init(hex: UInt32) {
        self.init(red: CGFloat((hex >> 16) & 0xFF) / 255,
                  green: CGFloat((hex >> 8) & 0xFF) / 255,
                  blue: CGFloat(hex & 0xFF) / 255, alpha: 1)
    }
}

extension Color {
    /// Resolves per appearance, so dark mode and live switching just work.
    init(light: UInt32, dark: UInt32) {
        self.init(uiColor: UIColor { $0.userInterfaceStyle == .dark ? UIColor(hex: dark) : UIColor(hex: light) })
    }
}

struct Theme: Sendable {
    var background: Color, surface: Color, elevated: Color
    var border: Color, borderStrong: Color
    var text: Color, textSecondary: Color
    var accent: Color, onAccent: Color
    var success: Color, warning: Color, error: Color

    static let paperAndInk = Theme(
        background: Color(light: 0xF4EFE6, dark: 0x14110E), surface: Color(light: 0xFBF8F2, dark: 0x1D1914),
        elevated: Color(light: 0xFFFFFF, dark: 0x27221B),
        border: Color(light: 0xDDD4C4, dark: 0x3A332A), borderStrong: Color(light: 0x8A7F6D, dark: 0x8C816F),
        text: Color(light: 0x1E1A16, dark: 0xF1EADD), textSecondary: Color(light: 0x5A5146, dark: 0xB5AA98),
        accent: Color(light: 0x8C2F1B, dark: 0xE8927A), onAccent: Color(light: 0xFBF8F2, dark: 0x14110E),
        success: Color(light: 0x2F6B3A, dark: 0x7BC48A), warning: Color(light: 0x8A5A00, dark: 0xE0B04D),
        error: Color(light: 0xA3261A, dark: 0xF0877A))
}

private struct ThemeKey: EnvironmentKey { static let defaultValue = Theme.paperAndInk }
extension EnvironmentValues { var theme: Theme { get { self[ThemeKey.self] } set { self[ThemeKey.self] = newValue } } }

// Use: @Environment(\.theme) private var theme ... .foregroundStyle(theme.text)
// Inject a custom theme: ContentView().environment(\.theme, myTheme)
```
Keep the hex values in the Swift file identical to the JSON; the JSON is what the contrast script verifies. Do not hard-code colors in views.

## Accessibility adaptations

- **Increase Contrast** (`@Environment(\.colorSchemeContrast) == .increased`): swap `border` for `borderStrong`, drop translucency.
- **Reduce Transparency** (`\.accessibilityReduceTransparency`): replace materials with solid `surface`/`elevated`.
- **Differentiate Without Color** (`\.accessibilityDifferentiateWithoutColor`): add icons/shapes to status colors.
- Verify contrast again after any tint, opacity or overlay (alpha lowers contrast).
