---
name: svg-and-lottie-animation
description: Create, optimize and embed vector animation with inline SVG, CSS, SMIL alternatives, JavaScript, and Lottie or similar JSON animation files for loaders, illustrations, icons, onboarding and empty states on web and mobile. Use this skill whenever an animated illustration, animated icon, loader, drawing effect or Lottie file is needed, when a vector animation is heavy or choppy, or when choosing between SVG, Lottie, video and CSS for motion.
---

# SVG and Lottie animation

Vector animation stays sharp at any size and is small when done right. Pick the lightest technology that does the job, and always give users a static and reduced-motion version. Method lives in `motion-design`; illustration style in `icons-and-imagery`.

## Choose the technology

| Need | Use |
|---|---|
| Simple icon or shape change (hover, toggle, check) | CSS transitions or keyframes on inline SVG |
| Line drawing, progress ring, morphing between a few shapes | SVG with `stroke-dasharray` and CSS or the Web Animations API |
| Complex illustration with many moving parts, made in a design tool | Lottie (JSON) with a lightweight player |
| Realistic scenes, filters, video-like content | Short compressed video (muted, looped, with a poster) |
| Interactive 3D or heavy generative effects | A canvas or WebGL scene, with a fallback image |
| Native app animation | Platform animation APIs, or a Lottie player for the platform |

## Inline SVG techniques

- Set a `viewBox` and let CSS control size. Use `currentColor` for fills and strokes so theme and dark mode work.
- Draw a line: set `stroke-dasharray` to the path length and animate `stroke-dashoffset` from the length to 0. Use `pathLength="1"` to avoid measuring.
- Animate `transform` (with `transform-box: fill-box; transform-origin: center`) and `opacity`. Avoid animating path data across large shapes unless the point counts match.
- Group elements and animate the group. Fewer animated nodes means smoother playback.
- Stagger parts with `animation-delay`, and keep the whole sequence short (under 2 seconds) unless it is a loop.

## Lottie

- Export from the design tool with simple shapes, few layers, no expressions, no unsupported effects, and no embedded raster images unless unavoidable.
- Keep files small: aim under about 50-100KB for UI animations. Remove hidden layers, round numbers, and compress.
- Load the player lazily and the file only when the element is near the viewport.
- Control playback: play once, loop only for ongoing states (loading), pause when off-screen, and stop for reduced motion (show the last or a representative frame).
- Provide a poster or static fallback while it loads.
- Match brand colors by editing the file or by using the player's color override, so dark mode can switch them.
- Make sure you own or have a license for any animation file you ship.

## Loaders and progress

- Use determinate progress when you know the percentage, indeterminate otherwise.
- Loops use linear or very gentle easing, and run smoothly at low CPU cost.
- If a loader is shown for under about 200ms, skip it to avoid a flash.

## Performance

- Test on a mid-range phone. Many animated nodes, big blurs and filters will drop frames.
- Prefer CSS and transforms to JavaScript per-frame updates.
- Rasterize or simplify complex gradients and masks if the animation stutters.
- Pause when the tab is hidden. Avoid several animations running at once.

## Accessibility

- Decorative animation is hidden from assistive technology. Meaningful animation (a status) has a text equivalent.
- Respect reduced motion: show a static frame or a simple fade.
- Never flash more than three times a second. Provide a pause control for content that moves longer than five seconds.
- Do not make essential information depend on the animation alone.

## Delivery checklist

1. Static fallback and reduced-motion behavior exist.
2. File size and load time are acceptable on a slow connection.
3. Colors work in light and dark.
4. It looks sharp at 1x, 2x and 3x, and at small sizes.
5. It stops when it is off-screen.
