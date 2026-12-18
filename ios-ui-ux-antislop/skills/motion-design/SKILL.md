---
name: motion-design
description: Plan and implement purposeful interface animation on web, iOS and Android, including when to animate, duration, easing, choreography, stagger, hierarchy of motion, performance and reduced motion. Use this skill whenever the person asks for animation, transitions, motion, polish or a more alive interface, when animation feels slow, janky or random, or when planning how a screen enters, changes and exits.
---

# Motion design

Motion explains change: where something came from, where it went, what is now in focus. If an animation does not explain, confirm or direct attention, remove it. The repo's exact duration values live in `ios-design-intelligence`; this skill is the method.

## When to animate

| Purpose | Example |
|---|---|
| Feedback | Button press, toggle, success check |
| Orientation | Screen slide in the direction of navigation, sheet rising from where it was triggered |
| Continuity | An item moving from a list to its detail view |
| Attention | A new item flashing briefly, an error shake |
| Delight (sparingly) | A reward moment after finishing a task |

Skip motion for frequent, repeated actions (typing, scrolling lists, menu opens many times a day), or keep it nearly instant.

## Timing

- Small feedback: about 100-150ms. Standard transitions: 200-300ms. Large moves and page-level changes: 300-450ms. Longer than about 500ms feels slow unless it is a deliberate moment.
- Exits are faster than entrances (about 60-70% of the entrance time).
- Scale duration with distance and size. A small chip is quick, a full-screen sheet is slower.
- Stagger list or card entrances by 30-60ms each, cap the total at about 400ms.

## Easing

| Situation | Curve |
|---|---|
| Entering (arrives and settles) | Ease-out (fast start, soft landing) |
| Leaving | Ease-in (slow start, speeds away) |
| Moving on screen between two places | Ease-in-out |
| Playful, physical feel | Spring with modest overshoot |
| Continuous loop (spinner) | Linear |

Springs feel natural for drag and release. Use gentle damping so nothing bounces for long. Avoid default linear transitions for movement.

## Choreography

- Animate the focal element first, secondary elements after, background last.
- Related items move together in the same direction with consistent timing.
- Elements that move the same distance use the same duration.
- Keep one motion language: same easing family, same distances, same stagger across the product.
- Never block interaction while animating. Make animations interruptible.

## Properties and performance

- Animate `transform` and `opacity`. They run on the compositor and stay smooth. Avoid animating width, height, top, left, margins or large shadows and blurs.
- Use `will-change` only briefly and only where needed.
- Pause or stop animation off-screen and in background tabs.
- Test on a mid-range phone with CPU throttling. Dropped frames look worse than no animation.
- Keep Lottie and video assets small. Prefer CSS, native animation APIs or SVG for simple motion.

## Reduced motion

- Honor the system reduced motion setting. Replace large movement, parallax, bounce and auto-playing loops with a short fade or an instant change. Keep essential feedback (state changes still need to be visible).
- Never flash content more than three times a second.
- Give a way to pause, stop or hide moving content that runs longer than five seconds.

## Implementation notes

- **Web:** CSS transitions and keyframes for most things, the Web Animations API for sequencing, a view transition for page changes (see `page-transitions`), IntersectionObserver for scroll triggers (see `scroll-and-entrance-animation`).
- **iOS:** SwiftUI `withAnimation`, `.transition`, `matchedGeometryEffect`, spring animations, and `UIAccessibility` reduce-motion checks.
- **Android:** Compose `animate*AsState`, `AnimatedVisibility`, `updateTransition`, shared element transitions, and the system animation scale setting.
- **Cross-platform:** use the platform animation library that runs off the main thread.

## Review

1. Say what each animation explains. Delete the ones with no answer.
2. Run through once at normal speed and once slowed down to catch jumps.
3. Check with reduced motion on and with a slow device.
4. Confirm nothing delays the person's next action.
