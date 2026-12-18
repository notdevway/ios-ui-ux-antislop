---
name: dark-mode-design
description: Design and implement dark mode and multiple themes that are comfortable, readable and consistent on web, iOS and Android, including surface layering, color adjustments, contrast, images, shadows, system versus manual switching and avoiding flash on load. Use this skill whenever adding dark mode, fixing a dark theme that looks muddy or glaring, supporting several themes, or reviewing a screen in dark appearance.
---

# Dark mode design

Dark mode is a second, deliberate design, not an inverted copy. Start from semantic color roles (see `design-tokens`), then define a dark value for every role.

## Surfaces and depth

- Avoid pure black backgrounds with pure white text on large areas. Use a very dark neutral (near 8-12% lightness) and off-white text (about 90-95%).
- Show elevation with lighter surfaces: background, surface, raised surface each a small step lighter. Shadows barely read on dark, so use borders or tonal steps.
- Keep surface steps subtle but visible. Test on a low-brightness phone and a bright room.
- Pure black can be right on OLED for full-screen media and some dedicated apps. Make it a choice, not a default.

## Color

- Desaturate and lighten accents. A saturated brand color that works on white often vibrates on dark.
- Re-check every text pair: body 4.5:1, large text 3:1, icons and borders 3:1.
- Avoid vibrant text on dark colored surfaces. Use on-color roles.
- Status colors: use lighter tints for text and icons, with dark tinted backgrounds for banners.
- Charts: pick a palette tested on the dark surface. Reduce the glow of bright series.
- White-on-dark text looks bolder than dark-on-white. Consider slightly lighter weight or looser line height for long reading.

## Imagery and media

- Provide dark variants of logos, illustrations and icons when they include dark pixels or transparent backgrounds that vanish.
- Dim very bright photos slightly or avoid white boxes around transparent images.
- Screenshots and embedded content with white backgrounds sit inside a framed container so they do not glare.
- Vector icons use current text color rather than fixed fills.

## Switching

- Default to the system setting. Offer a manual choice (System, Light, Dark) in settings and remember it.
- Switch live when the system setting changes while the app is open.
- Avoid a flash of the wrong theme on load: apply the saved or system theme before first paint (for web, set the theme attribute in the document head with a tiny inline script and set `color-scheme`).

## Implementation by platform

- **Web:** CSS custom properties with a `prefers-color-scheme: dark` block plus an optional data attribute for manual override. Set `color-scheme: light dark` so native controls, scrollbars and form fields match.
- **iOS:** semantic colors from the asset catalog or system colors that adapt. Use materials sparingly. Test with Increase Contrast.
- **Android:** a Material 3 dark color scheme, dynamic color where appropriate, and night resources for custom assets (see `android-material-ui`).

## Review checklist

1. Every screen, sheet, dialog, empty and error state, in dark.
2. Text, icons, borders and focus rings meet contrast.
3. No pure white boxes, hard-coded hex values or light-only images.
4. Elevation is readable without shadows.
5. Text over images has a scrim that works in both modes.
6. Disabled, hover, pressed and selected states are still distinguishable.
7. The switch persists and applies before first paint.
