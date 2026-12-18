---
name: premium-minimal-ui
description: Design a premium, calm, high-contrast minimal look for apps and sites, especially fintech, wallet, crypto, AI and lifestyle products, using soft light gradients, large confident type, black pill buttons, one vivid accent, generous radius and spacing, and a single hero illustration. Use this skill whenever the person asks for a premium, luxury, clean, modern, Apple-like, fintech or high-end look, when a design feels cheap or busy, or when a screen needs more polish without more decoration.
---

# Premium minimal UI

Premium comes from restraint: fewer elements, stronger contrast, better spacing and one memorable detail. Build the tokens first (`design-tokens`), then apply this recipe. Standing rules in `ui-screen-rules` still apply, including 44px targets and readable contrast.

Pick the palette from `color-palette-recipes` and the direction from `style-directions`. For glass panels see `glass-and-depth-ui`, for card grids `bento-layouts`, for the focal visual `hero-visuals-and-3d`, and for the bottom bar `navigation-bar-styles`.

## The recipe

| Ingredient | Do |
|---|---|
| Background | Very light neutral with a soft radial or spotlight gradient (for example a faint cone of white light from the top) on a cool or warm gray. Optional faint grid or noise at under 5% opacity |
| Type | One clean geometric or neo-grotesque sans. A large wordmark or title (40-64px), a quiet 16px supporting line in muted gray. Tight tracking on big text |
| Primary action | Full-width black pill (radius at least 24px), 52-56px tall, white 17px semibold label |
| Secondary action | Same pill shape, transparent with a 1.5px dark outline |
| Accent | One vivid color used only in tiny, intentional places (a dot, a delta arrow, an illustration highlight), or a deep tone of one hue for buttons. Never vivid color as text or as large areas |
| Surfaces | White cards and sheets, radius 20-28px, very soft shadow, no heavy borders |
| Illustration | One crisp isometric or line-and-fill illustration per screen, black outlines, white fills, a single accent fill |
| Density | Large margins (24px), few elements, big gaps between groups |
| Numbers | Large, bold, tabular figures for balances and prices, with a small colored delta beneath |

## Composition

1. **Hero first.** One focal element per screen: wordmark, balance, illustration. Everything else is secondary.
2. **Anchor actions at the bottom** within thumb reach. Two actions at most: one filled, one outlined.
3. **Align to one left edge** and one rhythm (8px scale). Center only the brand moment on the welcome screen.
4. **Use size and weight, not color**, to create hierarchy. Color is for status and the accent.
5. **Soften, do not decorate.** Depth comes from layered white surfaces and soft shadows, not gradients on controls.

## Making it feel expensive

- Spend effort on spacing and alignment before adding any effect.
- Pair a heavy number or title with very light supporting text, with real contrast (at least 4.5:1).
- Keep one subtle motion per screen: a slow light sweep, a gentle float on the illustration, a number count-up. Respect reduced motion (see `motion-design`).
- Use real, specific copy ("Send money in seconds"), not buzzwords.
- Make empty and loading states as polished as the main state (`ui-states`).
- Dark variant: near-black surface, off-white text, the accent stays small, white pill becomes the primary button (`dark-mode-design`).

## Illustration brief

- Isometric objects (cards, coins, devices, shields) built from simple extruded shapes.
- 2px black outline, white and light-gray fills, one accent fill, no gradients, no random sparkles.
- Leave space around it and let it bleed off an edge to feel larger than the screen.
- Provide it as vector (SVG) and match it to the type's visual weight.

## Do not

- Neon gradients, glassmorphism on every card, glowing shadows, purple-to-blue defaults.
- Several accent colors, or the accent on text that must be read.
- Tiny gray text on gray (the most common failure in minimal designs).
- Fake balances or addresses presented as real. Label sample data.
- Copying another product's brand, name, wordmark or illustrations. Take the principles, create your own identity.

## Finish with the checks

Run the screen checker for size, contrast and overflow, review in dark and with large text, and look at it on a real phone in daylight if you can. Minimal designs fail quietly on contrast and tap size.
