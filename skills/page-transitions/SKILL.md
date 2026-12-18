---
name: page-transitions
description: Design and implement transitions between screens, routes and views, including slide, fade, shared element and container transforms, sheet presentation, back and gesture behavior, the web View Transitions API, single page app routers and native navigation transitions. Use this skill whenever navigation feels abrupt or disorienting, when adding shared element or hero transitions, when animating route changes, or when matching native navigation motion in a cross-platform app.
---

# Page transitions

Transitions answer one question: where did I go, and how do I get back? Direction and continuity matter more than flair. Timing and easing come from `motion-design`; structure from `navigation-and-ia`.

## Choose the transition by relationship

| Relationship | Transition |
|---|---|
| Drill down (list to detail) | Slide in from the trailing side, or a shared element that grows into the detail |
| Go back | The reverse of the way in, and gesture driven where the platform expects it |
| Peer destinations (tabs) | Quick cross-fade, or no animation. Do not slide between tabs unless there is a spatial order |
| Temporary task or creation | Sheet or dialog rising from the bottom or from its trigger |
| Replace state (login to home) | Fade or a gentle scale, with no back stack |
| Expand a card or item | Container transform: the card becomes the page |
| Error or interruption | Fade or slide in a banner, never a full page transition |

## Principles

- Keep it short, about 250-350ms. Large full-screen moves can reach about 400ms. Exits are faster.
- Direction matches the information structure: forward moves content in one direction, back reverses it.
- Keep a persistent anchor (navigation bar, tab bar, a shared element) fixed while content changes, so people stay oriented.
- Make transitions interruptible and gesture-driven where possible. Edge swipe back should track the finger.
- Never block input while navigating, and never animate on slow loads. Show the new screen's skeleton right away (see `ui-states`).
- Respect reduced motion: use a short fade or an instant switch.

## Shared element transitions

- Pick the one element that carries identity (image, avatar, title) and animate it between positions. Fade the rest.
- Both ends need a stable identifier. Animate transform and clip, not layout.
- The destination is usable immediately. Do not wait for the animation to finish before showing real content.
- Provide a sensible fallback when the source is off-screen or missing.

## On the web

- For multi-page and single-page apps, use the View Transitions API where supported. Set `view-transition-name` on shared elements, and style `::view-transition-old` and `::view-transition-new` for the cross-fade and movement. Feature-detect and fall back to an instant navigation.
- In single page apps, keep the old view mounted until the new one is ready, restore scroll position on back, and manage focus: move it to the new page heading and announce the title change for screen readers.
- Update the document title and URL so back, forward and sharing work.
- Avoid long fade-to-white flashes between pages. Keep the background and header constant.

## Native

- **iOS:** use the standard navigation stack, sheet and tab transitions so interactive back swipe, large titles and system animations work. Use matched geometry or the navigation zoom transition for shared elements. Customize only when it clearly helps.
- **Android:** use the navigation component's default transitions with predictive back, container transform or shared element transitions in Compose, and respect the system animation scale setting.
- **Cross-platform:** use the native stack navigators so each platform keeps its own transitions (see `cross-platform-mobile-ui`).

## Sheets and overlays

- Sheets rise from the bottom with a drag handle, dismiss by swipe, tap outside or a Close button, and keep the underlying screen visible behind a soft scrim.
- Dialogs scale and fade in slightly from their origin. Keep them rare.
- Trap focus inside overlays, return focus to the trigger on close, and support Escape.

## Check

1. Can someone tell where they came from and how to go back, after every transition?
2. Does back restore the previous scroll position and state?
3. Does it work with a keyboard, a screen reader and reduced motion?
4. Is there any moment where the screen is blank or content jumps?
5. Does it hold 60fps on a mid-range device?
