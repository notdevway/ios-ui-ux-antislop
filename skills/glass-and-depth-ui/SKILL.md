---
name: glass-and-depth-ui
description: Build frosted glass, translucent layers, soft shadows, rim lights and layered depth that look refined and stay readable, including blur values, tint scrims, borders, highlights, backgrounds that make glass work, dark and light variants, performance and fallbacks, and when not to use glass. Use this skill whenever the person asks for glassmorphism, liquid glass, frosted panels, translucent navigation, a spatial or visionOS-like look, depth, elevation or layered cards, or when glass UI looks muddy, low contrast or heavy.
---

# Glass and depth UI

Glass works when there is something worth blurring behind it and text still reads. It fails when it is stacked on a flat background, used for everything, or applied without a tint. Palettes come from `color-palette-recipes`; the style context from `style-directions`.

## Anatomy of a good glass panel

| Layer | Value to start with (light / dark) |
|---|---|
| Backdrop blur | 16-28px blur, saturation boost 120-160% |
| Fill (tint) | white at 55-70% / white at 8-14% or surface color at 60-75% |
| Border | 1px, white at 50-70% / white at 12-20% |
| Top highlight | inner 1px line, white at 60% / 20%, or a faint gradient on the top edge |
| Shadow | 0 8px 30px black at 8-14%, no colored glow |
| Radius | 20-32px, with inner elements 8-12px smaller |

```css
.glass{
  background:rgba(255,255,255,.6);
  -webkit-backdrop-filter:blur(22px) saturate(140%);
  backdrop-filter:blur(22px) saturate(140%);
  border:1px solid rgba(255,255,255,.6);
  box-shadow:0 8px 30px rgba(14,15,18,.10), inset 0 1px 0 rgba(255,255,255,.7);
  border-radius:24px;
}
@media (prefers-color-scheme:dark){
  .glass{background:rgba(255,255,255,.08);border-color:rgba(255,255,255,.16);
         box-shadow:0 8px 30px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.14)}
}
@supports not (backdrop-filter:blur(1px)){.glass{background:rgba(245,246,248,.96)}}
```

## Give glass something to work with

- A smooth, soft background: a gradient or two or three blurred shapes in one hue family at 20-35% opacity, a blurred photo, or content scrolling underneath.
- Avoid busy, high-contrast patterns behind text. Add a scrim (a tinted layer) if the backdrop can change.
- Keep one or two glass levels per screen. Glass on glass on glass turns to mud.

## Legibility

- Measure text against the worst-case backdrop, not the average. Primary text at least 4.5:1 and muted at least 3:1 for large text.
- Light glass: near-black text. Dark glass: near-white text. Avoid mid-gray text on glass.
- Add a stronger tint to areas that hold small text (lists, forms, tables). Reserve the thin, clear glass for large titles, controls and decoration.
- Respect the Reduce Transparency setting (iOS) or contrast preferences by switching to an opaque surface.

## Depth system

1. **Base:** background gradient or photo.
2. **Surface:** cards, one soft shadow, optional hairline border.
3. **Raised:** menus, sheets, floating navigation with a stronger shadow and a highlight edge.
4. **Overlay:** modals with a dimming scrim (black at 30-45%).

Higher layers are lighter (dark mode) or have larger, softer shadows (light mode). Use the same light direction everywhere (usually from the top).

## Rim lights and 3D chips

- A glass tile can have a thin gradient border (brighter on the top-left, dimmer on the bottom-right) and a faint inner glow.
- For floating stat chips around a device, use consistent rotation (small, 4-8 degrees), shared blur and a soft shadow under each, and keep the content flat and readable.
- Do not animate blur radius. Animate position, opacity and scale.

## Neumorphism and soft shadows

- Neumorphic (extruded same-color) controls have low contrast and weak affordance. If used, only for large decorative elements, never for small text controls, and always with a visible border or label.

## Performance and fallbacks

- Backdrop blur is expensive. Limit it to a few large panels, avoid it on long scrolling lists and on low-end devices, and never animate the blurred element's size every frame.
- Provide a solid fallback when blur is unsupported or reduced transparency is on.
- Test on a mid-range phone.

## Do not

- Glass buttons with glass labels (unreadable).
- Colored glow shadows and rainbow borders.
- Rotating or parallaxing every glass element.
- White text on light glass.
- Glass over a flat white page (it just looks gray).
