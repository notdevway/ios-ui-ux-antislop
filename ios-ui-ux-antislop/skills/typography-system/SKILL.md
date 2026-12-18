---
name: typography-system
description: Choose and apply type for interfaces and marketing pages, including font selection, type scale, weights, line height, line length, alignment, numerals, hierarchy and readability on small screens, plus loading fonts without layout shift. Use this skill whenever text looks cramped, flat or inconsistent, when picking fonts for a new design, when building headings and body styles, or when a dense data screen needs readable numbers.
---

# Typography system

Type carries most of an interface. Good hierarchy comes from few sizes, clear weight contrast and generous spacing, not from many fonts. Token values live in `design-tokens`; this skill covers how to choose and use them.

## Choosing fonts

- Default to the platform system font (San Francisco, Roboto, Segoe, system-ui stack). It is native, fast, supports many scripts and honors user settings.
- A custom font is justified by brand, not habit. Use at most two families: one for headings and one for text, or just one.
- Pair by contrast: a distinctive heading face with a neutral text face. Do not pair two similar fonts.
- Check the font covers the languages you ship (Latin extended, Cyrillic, Greek, Arabic, Hebrew, Devanagari, CJK). Provide fallbacks per script.
- Monospace is for code, ids and aligned data only.

## Scale and hierarchy

| Level | Size (px) | Weight | Line height |
|---|---|---|---|
| Display | 40-64 | 600-700 | 1.05-1.15 |
| H1 | 32-40 | 600-700 | 1.15-1.25 |
| H2 | 24-28 | 600 | 1.25 |
| H3 | 18-22 | 600 | 1.3 |
| Body | 16-18 | 400 | 1.45-1.6 |
| Small / caption | 13-14 | 400-500 | 1.4 |
| Label / button | 14-16 | 500-600 | 1.2 |

- Establish rank with three tools at once: size, weight and color (muted for secondary). Use at least two to separate levels.
- Never go below 16px for body and fields on phones. Captions stay at 13px or larger (standing rule 2).
- Use two or three weights. Avoid thin weights for small text.
- Skip heading levels only in the visual sense, never in markup.

## Readability

- Line length 45-75 characters. Cap paragraph containers (for example 65ch).
- Align text left (right for right-to-left scripts). Avoid justified text on narrow columns and center alignment for more than two or three lines.
- Space paragraphs by line height, not by empty lines. Space headings more above than below so they attach to the text they introduce.
- Letter-spacing: slightly negative for very large headings, slightly positive for small uppercase labels. Leave body text at normal.
- Avoid all caps for more than a few words. Avoid underline except for links.
- Contrast at least 4.5:1 for text. Check muted text carefully.

## Numbers and data

- Use tabular (monospaced) figures in tables, prices and counters so columns align and values do not jiggle when they change.
- Right-align numbers in columns, with the same decimals.
- Show units in a smaller or lighter style next to the value.
- Abbreviate large numbers only when space forces it (1.2K, 3.4M), and keep one style across the product.

## Responsive and accessible type

- Scale with user settings: rem or text styles on web, Dynamic Type on iOS, sp on Android. Test at 200%.
- Fluid headings with a clamp between a minimum and maximum size. Keep body fixed or nearly so.
- Allow wrapping and growth. Avoid fixed heights on text containers and truncation of essential text.
- Do not use images of text.

## Loading fonts

- Prefer system fonts or self-hosted subsets. Use `font-display: swap` and pick a fallback with similar metrics to minimize layout shift.
- Preload only the one or two files used above the fold. Load weights you actually use.

## Common mistakes

- Six sizes that differ by 1-2px. Use a clear ratio.
- Bold everything. When all is bold nothing is.
- Gray text on gray surfaces.
- Mixed alignment in one block.
- Tiny labels in dense UIs. Gain density from spacing and grouping, not from shrinking text.
