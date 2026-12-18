---
name: recreate-motion-from-reference
description: Recreate an animation you have seen, from a screen recording, gif, mp4, Lottie file, link to a live page or a description, by measuring it and rebuilding it in your own code with your own assets, then comparing the copy against the reference until it matches. Use this skill whenever the person says make it animate like this, match this motion, copy the feel of this transition, or supplies a video or gif of an effect to reproduce.
---

# Recreate motion from a reference

Do not guess an animation from a single glance. Measure the reference, build, record your version the same way, compare, and repeat. Recreate the motion behavior, timing and feel using your own brand, content and assets. Do not copy another product's proprietary artwork, code, logos or text.

## 1. Understand the target

- Confirm what is being matched: the whole screen or one element, which moment (entrance, hover, loop, scroll), and where it will live in the project (file and component).
- Note the context the animation depends on: viewport size, trigger (load, scroll position, hover, tap), and the starting and ending states.
- If the reference is a live page, note the exact trigger and interact with it at a few viewport sizes.

## 2. Capture the reference

- **Video or gif:** extract frames at a fixed rate with `ffmpeg` (for example 30 or 60 per second) for the section of interest, and a contact sheet to see the whole motion at once.
- **Live page:** record the page with a headless browser at a fixed viewport and frame rate while triggering the effect, then extract frames the same way.
- **Lottie or SVG:** read the file. Keyframes, easing and durations are in the data. Prefer reusing the data only if the license and ownership are yours.
- Keep the clip short and cropped to the element. Use identical dimensions every time you capture.

## 3. Measure

Fill in a small table, element by element.

| Element | Property | From | To | Start (ms) | Duration (ms) | Easing |
|---|---|---|---|---|---|---|

- Properties to look for: position (x, y), scale, rotation, opacity, blur, color, clip or mask, shadow, size.
- Find start and end frames by checking when pixels first and last change. Duration is frames times frame time.
- Infer easing by sampling the progress at several frames: fast then slow suggests ease-out, slow then fast ease-in, an overshoot suggests a spring. Fit a cubic-bezier or spring parameters and test.
- Note the order and offsets between elements (stagger) and any loops or delays between repeats.
- Note what stays still. Often only two or three properties move.

## 4. Build

- Implement with the simplest tool that fits: CSS transitions or keyframes, the Web Animations API, the platform animation framework, SVG or Lottie for illustrations.
- Animate transform and opacity where possible (see `motion-design`).
- Put the measured numbers in named constants so they are easy to adjust.
- Use your own assets and content. Match the behavior, not the brand.
- Add reduced-motion behavior and make it interruptible.

## 5. Compare and iterate

1. Record your build under the same conditions: viewport, frame rate, trigger, crop.
2. Extract frames and place the reference and the copy side by side at the same timestamps. A contact sheet or stacked strip works well.
3. Compare each element: start time, duration, distance, easing shape, final state.
4. Fix the biggest difference first. Re-record. Stop when differences are below what a viewer would notice (roughly one frame of timing and a few pixels of position).
5. Check at other viewport sizes and on slow hardware.

## 6. Report

Say what you matched and how you verified it (what was recorded, at what frame rate), the final timing table, what you could not match (for example hidden shaders or proprietary assets), and any differences you left on purpose.

## Common pitfalls

- Matching the look of one frame but not the timing.
- Treating a spring as a bezier curve (or the reverse) and wondering why the end feels off.
- Forgetting the initial delay or the hold between loops.
- Animating layout properties to match a movement that was a transform in the original.
- Comparing recordings captured at different sizes or frame rates.
- Shipping the reference's text, images or logos in place of your own.
