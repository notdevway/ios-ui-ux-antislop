---
name: design-tokens
description: Define a small, consistent set of design tokens (color roles, type scale, spacing scale, radius, elevation, motion durations) before building any new interface, so the result looks designed instead of assembled from random values. Use this skill when starting a new app, page or theme, when styling is inconsistent, when adding dark mode, when a screen mixes many font sizes or spacing values, or when the person asks for a brand look, a palette or a style system on iOS, Android or web.
---

# Design tokens

Pick values once, name them by role, and use only the names. Random one-off values are the main reason generated UI looks cheap.

## Order of work

1. Choose the personality in a few words (calm, playful, technical, premium).
2. Define color roles, then type, then spacing, then shape and depth.
3. Check contrast for every text and background pair, in light and dark.
4. Build with tokens only. A value that is not a token needs a reason.

## Color roles

Name colors by what they do, never by hue.

| Role | Purpose |
|---|---|
| `bg` | Page background |
| `surface` | Cards, sheets, inputs (one step from bg) |
| `surface-raised` | Menus, popovers, modals |
| `text` | Primary text |
| `text-muted` | Secondary text, still at least 4.5:1 |
| `border` | Dividers and outlines |
| `accent` | The one brand color: primary buttons, links, selection |
| `on-accent` | Text and icons on the accent color |
| `success`, `warning`, `danger` | Status, always paired with an icon or word |

Start from a ready, contrast-checked palette in `color-palette-recipes` and a direction from `style-directions` rather than inventing hues. Run `scripts/palette_audit.py` on the result.

Rules:

- One accent color. Add a second only when the product needs it.
- Neutrals do most of the work. Tint them slightly toward the accent hue for cohesion.
- Status colors are never the only signal. Add text or an icon.
- Dark mode is a separate mapping of the same roles, not inverted colors. Lower surface contrast, avoid pure black on pure white, and desaturate accents a little.
- Text contrast at least 4.5:1 (3:1 for large text). Measure it, do not eyeball it.

## Type scale

Use one family (the system font is a good default) and six or seven sizes from a ratio near 1.2 to 1.25.

| Step | Size (px) | Use |
|---|---|---|
| caption | 13 | Metadata, axis labels |
| body | 16 | Paragraphs, fields, list items |
| lead | 18-20 | Intro text |
| h3 | 22-24 | Section titles |
| h2 | 28-32 | Page sections |
| h1 | 36-48 | Page title, hero |

Line height about 1.5 for paragraphs, 1.2 for headings. Limit line length to 60-75 characters. Use two or three weights at most.

## Spacing, shape, depth

- Spacing scale on a 4 base: 4, 8, 12, 16, 24, 32, 48, 64. Label-to-field is the small end, field-to-field the middle, group-to-group the large end.
- Radius: pick two or three (for example 8, 12, 20, and full for pills) and keep nested radii concentric (inner radius is outer radius minus padding).
- Elevation: at most three levels. In dark mode show depth with lighter surfaces, not heavier shadows.
- Borders: 1px, low contrast. Prefer spacing and surface contrast over many boxes.

## Motion tokens

Three durations cover most needs: about 120ms for small feedback, 200-250ms for standard transitions, 350-400ms for large emphasis. Use ease-out for entering, ease-in for leaving. Respect reduced motion. Exact values for this repo live in `ios-design-intelligence`.

## Output format

Express tokens in the platform's native form:

- Web: CSS custom properties on `:root`, with a `prefers-color-scheme: dark` override block.
- iOS: an asset catalog or a small `Theme` type with semantic colors.
- Android: a Material 3 color scheme and typography in the theme (see `android-material-ui`).

Example (web):

```css
:root {
  --bg: #fafaf8; --surface: #ffffff; --text: #1c1c1a; --text-muted: #5c5c57;
  --border: #e4e3dd; --accent: #2f5d50; --on-accent: #ffffff; --danger: #b3261e;
  --space-1: 4px; --space-2: 8px; --space-3: 12px; --space-4: 16px; --space-6: 24px; --space-8: 32px;
  --radius-sm: 8px; --radius-md: 12px; --radius-lg: 20px;
}
@media (prefers-color-scheme: dark) {
  :root { --bg: #121211; --surface: #1b1b19; --text: #ecece8; --text-muted: #a5a59e;
          --border: #2e2e2b; --accent: #7fb5a4; --on-accent: #0f1f1a; --danger: #f2b8b5; }
}
```

## Anti-slop checks

- More than seven distinct font sizes or more than one off-scale spacing value per screen: consolidate.
- Gradient everywhere, glow shadows, purple-to-blue defaults: replace with flat surfaces and one accent unless the brand needs more.
- Gray text on gray surface under 4.5:1: darken the text.
- Different corner radii on neighboring cards: unify.
