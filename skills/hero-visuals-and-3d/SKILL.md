---
name: hero-visuals-and-3d
description: Create strong hero visuals for apps, landing pages and product pages using 3D renders, glossy objects, isometric illustrations, floating UI cards, device mockups, product cutouts on soft shapes and layered composition, with lighting, shadow, cropping, backgrounds, performance and accessibility. Use this skill whenever a screen or page needs a memorable focal image, when a design feels empty or generic, when composing product or device showcases, or when choosing between 3D, illustration and photography.
---

# Hero visuals and 3D

One strong focal visual lifts an otherwise simple layout. It should be on-brand, high quality and light to load. Style context comes from `style-directions`, color from `color-palette-recipes`, image practice from `icons-and-imagery`.

## Pick the type of hero

| Type | Use when | Notes |
|---|---|---|
| Product cutout on a soft shape | Physical products (shoes, audio, devices) | Large product, circle or blob behind it, soft cast shadow, a deeper tint of the page color for the shape |
| 3D object or character | Abstract products (finance, wellness, AI) | One simple glossy object in the brand hue family, soft studio lighting |
| Isometric illustration | Explaining systems, wallets, security | Black outlines, white fills, one accent fill |
| Floating UI cards | SaaS, fintech, dashboards | Slightly rotated cards or glass chips arranged around a phone or window |
| Device mockup | App launches | Real app screens inside the frame, subtle tilt and shadow |
| Photography | People, places, food, lifestyle | Real, cropped with intent, consistent grading |
| Typographic | Editorial brands | Huge type is the visual, with a small supporting object |

## Composition

- One focal element, 40-60% of the visible area on a landing page hero, larger and cropped on mobile.
- Overlap and layering: object over the shape, shape partially behind the text, a secondary element peeking in. Depth comes from overlap.
- Use the rule of thirds and a clear diagonal. Place the object so it points toward the headline or the button.
- Leave empty space around the object. Do not fill corners with extra decoration.
- Keep text and primary action clear of the busiest area of the visual.

## Lighting and finish

- Pick one light direction (top-left is common) and keep highlights, shadows and reflections consistent.
- Soft, large, low-opacity shadows under objects, with a tinted shadow (the page hue, darker) instead of black.
- Glossy materials: one broad highlight, one rim light, subtle reflection. Matte materials: soft gradient, tiny grain.
- Keep gradients within one hue family and limit the palette to the brand plus neutrals (`color-palette-recipes`).
- Avoid visual noise: no random sparkles, lens flares or floating geometric confetti.

## Floating UI cards

- 3-5 cards around a central device or title, each a different size, rotated 3-8 degrees at most, all with the same radius and shadow.
- Content in each card is real, readable and relevant (a balance, a streak, a status). Not lorem ipsum, and clearly sample data.
- Depth cue: nearer cards are larger and sharper, farther cards smaller and slightly blurred.
- Gentle idle motion (floating 4-8px over 4-6 seconds, offset per card). Off for reduced motion (`motion-design`).

## Product pages

- Product on a color-matched circle or arc, with a headline that overlaps the edge of the shape for energy.
- Provide color or variant chips that swap the image, with a quick cross-fade.
- Show the key spec near the product (battery, price) with a bold number.
- Keep the call to action single and high contrast.

## Producing the assets

- Prefer vector (SVG) for illustration and shapes. For 3D, export transparent PNG or WebP at 2x, or short looping video for subtle rotation.
- Compress aggressively. Target under 200KB for a hero image on mobile, and under 150KB for each supporting card.
- Provide a lightweight placeholder (dominant color or blurred preview) and reserve the space to avoid layout shift.
- Do not use copyrighted characters, brand products or someone else's renders. Create or license your own.
- If real assets are not available, build a simple original illustration with CSS or SVG shapes and label it as a placeholder.

## Accessibility and performance

- Decorative visuals get empty alt text. Meaningful product images get a short description.
- Text over images uses a scrim for 4.5:1 contrast.
- Lazy-load below-the-fold visuals, preload the hero image only, and pause heavy animation when off-screen.
- Test on a throttled network. The page must be usable before the visual loads.

## Check

1. Squint test: is there one clear focal point?
2. Remove the visual: does the page still communicate?
3. Check contrast of text over and near the visual in light and dark.
4. Check weight (KB), load time and layout shift.
