---
name: icons-and-imagery
description: Choose, draw and use icons, illustrations, photos, avatars and image treatments in interfaces so they are consistent, accessible and purposeful, including icon grids and stroke weights, labels, empty-state art, image cropping, placeholders and avoiding generic stock or decorative clutter. Use this skill whenever icons or images are added to a screen, when a UI mixes icon styles, when a page feels bare or cluttered, or when picking an illustration or photo direction.
---

# Icons and imagery

Icons and images should explain, not decorate. Pick one style, apply it everywhere and always make sure the meaning survives without the image. Color tokens come from `design-tokens`; accessibility from `accessibility-audit`.

## Icons

- Use one icon set with one style (outline or filled, one stroke weight, one corner style) across the product. Mixing sets is the most common tell of a cobbled-together UI.
- Prefer the platform's native icon set on native apps so they match system weights and sizes. On the web choose a consistent open-licensed set or draw your own.
- Draw custom icons on a fixed grid (for example 24 x 24 with 2px stroke, 2px padding, consistent corner radius). Align optically, not just mathematically.
- Sizes: 16, 20, 24 for UI, 32 and up for features. Keep touch targets at 44px with padding even if the glyph is 20px.
- Icons use the text color token and adapt to dark mode.
- Labels beat icons for unfamiliar actions. Pair icon with text in navigation and primary buttons. Icon-only is fine for universal symbols (close, search, back) with an accessible name and a tooltip on pointer devices.
- Do not use an icon for a meaning it does not have (a heart for "save" and "like" in one product). One meaning per icon.
- Selected and unselected states differ by more than color (filled versus outline, or a marker).
- Mark decorative icons as hidden from assistive technology. Give meaningful ones an accessible name.

## Illustrations

- Choose a direction: geometric, hand-drawn, isometric, abstract. Keep palette, line weight and level of detail consistent.
- Use illustration where it helps (empty states, onboarding, errors, concept explanations), not to fill space.
- Limit palette to the brand tokens plus one or two supporting tints. Provide a dark variant.
- Keep them light: vector (SVG), compressed. Avoid text inside the artwork.
- Illustrations support the message. The text and the action must work without them.

## Photography

- Show real products, real places, real people when authenticity matters. Avoid generic stock that could belong to any company.
- Keep a consistent crop, aspect ratio, color treatment and focal point across a set. Use `object-fit: cover` with a chosen focal position so faces and products are not cut.
- Provide a background color or blur placeholder while loading, and reserve space to avoid layout shift.
- Overlay text only on a solid or gradient scrim that gives 4.5:1 contrast.
- Represent diverse people accurately and respectfully. Do not use people as filler.
- Compress and serve responsive sizes and modern formats.

## Avatars and thumbnails

- Circle or rounded square, one shape per product. Fallback to initials on a deterministic color, then to a neutral icon.
- Sizes from a small set (24, 32, 40, 64). Handle missing, slow and broken images.

## Logos and brand marks

- Keep clear space and minimum size. Provide light and dark versions, a compact mark and a full lockup.
- Never stretch, recolor outside the palette or place on low-contrast backgrounds.

## Alt text

| Image role | Alt |
|---|---|
| Informative (chart, product photo) | Describe what matters for the task, in a short sentence |
| Functional (icon button, linked image) | Describe the action or destination |
| Decorative | Empty alt text or hidden |
| Complex (infographic) | Short alt plus a longer text alternative nearby |

## Do not

- Emoji as icons in a serious interface.
- Placeholder images that look real but mislead (fake product photos, fake faces presented as customers).
- Decorative shapes, blobs and gradients added only to fill empty areas.
- Mixed corner radii and stroke weights across icons in one toolbar.
- Copyrighted images or icon sets used without checking their license terms.
