---
name: style-directions
description: Choose a coherent visual direction before designing, from a catalog of premium styles (soft light fintech, dark bento dashboard, monochrome glass, sage commerce, blush lifestyle, pastel wellness, spatial glass over imagery, aurora dark glass), each with palette, type, shape, depth, motion and what to avoid. Use this skill whenever the person describes a vibe (premium, modern, clean, futuristic, playful but classy), shares reference images, asks which style fits their product, or when a design lacks a clear point of view.
---

# Style directions

Pick one direction and commit. A coherent mid-complexity design beats a clever mix. Start from the product, audience and mood, choose the direction below, take its palette from `color-palette-recipes`, and its tokens from `design-tokens`.

## How to choose

| Product or mood | Direction |
|---|---|
| Money, wallets, banking, crypto | Soft light fintech, or Dark bento |
| Analytics, admin, trading | Dark bento |
| Social, creator, premium subscription | Monochrome glass |
| Shopping, sports, eco, hardware | Sage commerce |
| Beauty, fashion, events | Blush lifestyle |
| Mental health, habits, kids' parents, wellness | Pastel wellness |
| Smart home, spatial, device control | Spatial glass |
| AI, developer tools, launch pages | Aurora dark glass |

When references are provided, name what they share (for example: tinted neutrals, one dark primary button, large radius, soft shadows, big numerals) and apply those traits with your own brand, content and illustration. Do not copy another product's name, layout, artwork or logo.

## The directions

### 1. Soft light fintech
- Palette: Silver and ink. Background with a soft spotlight gradient, white surfaces, black pill buttons.
- Type: clean sans, large wordmark or balance, quiet supporting text.
- Shape and depth: radius 20-30px, very soft shadows, layered white cards.
- Hero: one isometric or glossy 3D object. Accent only as a tiny fill.
- Skills: `premium-minimal-ui`, `hero-visuals-and-3d`.

### 2. Dark bento dashboard
- Palette: Graphite. Cards in two surface steps, one pale-blue gradient hero card, muted positive and negative colors.
- Layout: modular grid of cards with different spans, a floating pill navigation at the top, a hero number, a chart card, a list card, a payment card.
- Shape and depth: radius 20-24px, 1px low-contrast borders, no heavy shadows.
- Skills: `bento-layouts`, `data-visualization`, `dashboard-design`.

### 3. Monochrome glass
- Palette: grayscale from near-black to light silver, one or no accent. Photography in black and white.
- Surfaces: frosted translucent panels over a smooth gray gradient, thin bright borders, black pill buttons.
- Mood: editorial, exclusive, creator-focused.
- Skills: `glass-and-depth-ui`.

### 4. Sage commerce
- Palette: Sage and pine. Pale green background, white cards, deep green primary, mint highlights.
- Hero: a large product image on a soft circle or blob, with a soft cast shadow. Bold condensed headline.
- Layout: floating dark bottom navigation with a raised center action, chip filters, product cards with a quick-add button.
- Skills: `hero-visuals-and-3d`, `navigation-bar-styles`, `landing-page-design`.

### 5. Blush lifestyle
- Palette: Blush. Pink-to-white vertical gradient, white translucent sheets, black pill buttons, one rose highlight.
- Type: an elegant italic or serif accent line next to a clean sans for UI.
- Hero: a glossy translucent object or flower, large and cropped.
- Skills: `premium-minimal-ui`, `icons-and-imagery`.

### 6. Pastel wellness
- Palette: Mint (or a soft yellow or lilac variant for sibling screens), white cards, deep green primary button.
- Hero: a friendly soft 3D character or blob with a gentle gradient, small floating label chips, handwritten notes in a second typeface used sparingly.
- Layout: stacked cards with slight offset and scale, generous empty space.
- Skills: `motion-design` (gentle float), `micro-interactions`.

### 7. Spatial glass
- Palette: translucent light panels over a blurred real photo or room, white text with a dark scrim where needed.
- Layout: a large rounded glass container with rounded tiles inside, a floating vertical or bottom nav, circular controls.
- Rules: every text-on-glass pair must still meet contrast, so add a tint scrim to the glass.
- Skills: `glass-and-depth-ui`.

### 8. Aurora dark glass
- Palette: Midnight. Dark background with soft colored light behind frosted cards, metallic or glass 3D chips for stats.
- Hero: a device or object floating with a few glass tiles around it, soft rim light.
- Rules: keep colored light low-saturation and low-opacity, and keep text on solid-enough surfaces.
- Skills: `glass-and-depth-ui`, `hero-visuals-and-3d`, `svg-and-lottie-animation`.

## Locking the direction

Write the choice in four lines at the top of the work: direction, palette recipe, type pairing, shape and depth values. Re-read them before adding any new element. If an element does not belong to the direction, change the element.

## Quality gate

- Does the design read as one direction at a glance?
- Is there one hero element per screen?
- Are there at most one accent hue and two typefaces?
- Do all palette pairs pass contrast (`color-palette-recipes`)?
- Is the content real and specific?
