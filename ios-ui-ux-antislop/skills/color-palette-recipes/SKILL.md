---
name: color-palette-recipes
description: Build refined, premium color palettes and gradients instead of childish, neon, rainbow or default purple-and-pink schemes. Gives ready palettes with verified contrast for light, dark, pastel, monochrome and glass looks, plus rules for saturation, tinted neutrals, accents, gradients, status colors and dark mode. Use this skill whenever colors are chosen for any interface, when a design looks kiddish, garish, flat or like generic AI output, or when the person asks for a palette, a gradient or a more premium color feel.
---

# Color palette recipes

Premium color is mostly neutral. A tinted background, a deep text color, one accent used sparingly, and gradients that stay inside one hue family. "Slop" color comes from the opposite: many saturated hues, purple-to-pink gradients, neon on white and primary-color buttons. Define roles with `design-tokens`, then fill them from a recipe below. Check the result with `scripts/palette_audit.py`.

## The rules that matter

1. **Neutrals first.** About 90% of every screen is background, surface and text. Tint neutrals slightly toward the brand hue (a cool gray, a warm paper, a green-gray) instead of pure gray, pure white or pure black.
2. **One accent.** A single hue (plus its tints) carries the brand. A second accent exists only for status. No rainbow.
3. **Control saturation.** Large areas stay low in saturation (under about 25%). Mid-saturation (30-60%) for tints and illustration. High saturation only for tiny fills such as a dot, a delta arrow or a progress end, and never as text on white.
4. **Dark accents on light, light accents on dark.** A deep forest, graphite or black primary button looks expensive on light. On dark surfaces use a soft light tint (pale sky, mint, lilac) for the accent, with dark text on it.
5. **Gradients stay in family.** Same hue, lightness steps (a pale sky blue to a deeper blue), or two neighboring hues at most (blue to teal). Avoid purple-to-pink, orange-to-magenta, and rainbow sweeps. Keep gradients as backgrounds, hero cards and illustration fills, not on every button.
6. **Text colors are fixed.** Primary text is near-black or near-white with a hint of tint. Secondary text meets 4.5:1. No colored body text.
7. **Status colors are muted and paired with an icon or word.** Success green, warning amber, danger red, each in a text shade (dark on light) and a tint shade (for backgrounds).
8. **Dark mode is its own palette**: very dark tinted surfaces (not pure black), layered one small step lighter, off-white text, lighter and slightly desaturated accent.

## Recipes (light)

| Name | Mood | bg | surface | text | muted | accent | on accent |
|---|---|---|---|---|---|---|---|
| Paper and forest | Calm, editorial, trustworthy | `#f6f3ec` | `#ffffff` | `#1d1b16` | `#5b574c` | `#2f5d50` | `#ffffff` |
| Silver and ink | Fintech, premium, minimal | `#eef0f4` | `#ffffff` | `#0e0f12` | `#4b5260` | `#0e0f12` | `#ffffff` |
| Sage and pine | Commerce, sport, nature | `#e6f1e9` | `#ffffff` | `#0f2a21` | `#4a645a` | `#0f4a3a` | `#ffffff` |
| Blush | Beauty, lifestyle | `#fde8ec` | `#ffffff` | `#2a1418` | `#6b4a52` | `#1d1d1f` | `#ffffff` |
| Mint | Wellness, soft pastel | `#eef8f0` | `#ffffff` | `#10281c` | `#4b6a58` | `#14382a` | `#ffffff` |
| Warm sand | Hospitality, craft | `#f4ece1` | `#fffaf3` | `#241a12` | `#6a5646` | `#8a3b12` | `#ffffff` |

## Recipes (dark)

| Name | Mood | bg | surface | text | muted | accent | on accent |
|---|---|---|---|---|---|---|---|
| Graphite | Dashboards, bento, finance | `#111215` | `#1a1c20` | `#f2f3f5` | `#a4a9b3` | `#8ec5ff` | `#0b1b2e` |
| Midnight | Glass, crypto, AI | `#0d0e12` | `#17181e` | `#f4f4f6` | `#a9acb6` | `#9db7ff` | `#0c1226` |

All text, muted and accent pairs above measure at least 5.5:1 against their backgrounds, and on-accent text at least 7:1. Extra surface steps: lighten the surface by 3-4% lightness per level in dark mode, and use `border` at about 8% white (dark) or 8% black (light).

## Tints and status

| Use | Light | Dark |
|---|---|---|
| Success text / tint | `#14703a` / `#dff0e6` | `#6fd6a0` / `#14301f` |
| Warning text / tint | `#8a3b12` / `#fbeadb` | `#f2b574` / `#33230f` |
| Danger text / tint | `#a3261a` / `#fbe3e0` | `#ff8f86` / `#3a1714` |
| Info text / tint | `#1f4f8f` / `#e1ecfa` | `#8ec5ff` / `#10233a` |

## Gradient recipes

- **Soft spotlight (light backgrounds):** radial gradient from white at the top center to the background color to a slightly deeper tint at the bottom. Optional faint grid under 5% opacity.
- **Hero card (dark UI):** 135deg from a pale tint of the accent (`#e8f3ff`) to a mid tone (`#8ec5ff`), dark text on top.
- **Surface sheen:** a 1px top highlight (white at 10-18% opacity) and a very faint vertical gradient (2-4% lightness change).
- **Atmosphere behind glass:** two or three large blurred blobs in one hue family at 20-35% opacity.
- **Data series:** lightness steps of one hue (pale, mid, deep) plus one contrasting accent for the focus series.

## Fix-it table for slop colors

| You see | Replace with |
|---|---|
| Purple-to-pink or blue-to-purple hero | Same-hue gradient from a recipe, or a flat tinted background |
| Neon green, hot pink or electric blue text | Deep tone of the hue as text, the bright tone only as a small fill |
| Pure `#000` on pure `#fff` everywhere | Tinted near-black on a tinted off-white |
| Gray text on gray surface | Muted text color from a recipe (at least 4.5:1) |
| Five unrelated card colors | One surface color, with a small colored dot or icon tint per category |
| Red and green only for good and bad | Muted status colors plus an icon, arrow or word |
| Multi-color buttons | One primary (deep accent), one outline secondary |
| Colored drop shadows and glows | Soft neutral shadows at 8-15% opacity |

## Workflow

1. Pick a recipe by mood (see `style-directions`). Change at most the accent hue.
2. Write the tokens (`design-tokens`) and use only tokens in components.
3. Run `python3 scripts/palette_audit.py` on the files. Fix every finding.
4. Measure contrast (`scripts/check_screen.mjs`) in light and dark.
5. Squint test: blur the screen. You should see calm neutral areas, one clear primary action and a few small points of accent.
