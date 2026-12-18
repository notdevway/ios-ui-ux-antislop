---
name: ui-performance
description: Make interfaces feel fast and stay smooth on web and mobile, covering perceived performance, loading order, skeletons, image and font handling, layout stability, animation smoothness, long lists, input responsiveness, bundle size and how to measure. Use this skill whenever a screen is slow, janky or shifts while loading, when building lists with many items, when adding animation, or before shipping to ensure a good experience on mid-range devices and slow networks.
---

# UI performance

Speed is a feature people feel. Optimize what they perceive first (when something useful appears, how soon taps respond, whether motion is smooth), and measure on mid-range devices and slow networks, not just a developer machine.

## Targets

| Experience | Target |
|---|---|
| Response to a tap or key | Visible feedback within 100ms |
| Anything longer than 400ms | Progress shown immediately (standing rule 4) |
| Main content visible | About 2.5 seconds or less on a typical mobile connection |
| Layout shift | Nearly none after first paint |
| Scrolling and animation | 60 frames per second (about 16ms per frame), no dropped frames |

## Perceived performance

- Show structure immediately: app shell, skeletons shaped like the content, placeholders with reserved space.
- Load the most important content first. Defer below-the-fold images, secondary panels and heavy widgets.
- Keep old content visible while refreshing. Update in place instead of blanking.
- Use optimistic updates for low-risk actions (see `ui-states`).
- Prefetch the likely next screen or data when the person shows intent (hover, focus, scroll near end).
- Avoid full-screen blocking spinners for quick actions.

## Layout stability

- Set width and height or aspect ratio on images, videos and embeds.
- Reserve space for ads, banners and late-loading components.
- Use font fallbacks with similar metrics and swap behavior so text does not jump.
- Do not insert content above what the person is reading.

## Images and fonts

- Serve the right size and format for each screen density. Lazy-load off-screen images. Compress.
- Use vector (SVG) for icons and simple illustration.
- Subset fonts, self-host, limit weights, and preload only what the first screen uses.

## Code and bundles

- Split code by route and by heavy feature. Lazy load dialogs, charts and editors.
- Remove unused dependencies. Prefer small libraries and native platform features.
- Avoid blocking scripts. Defer or load asynchronously.
- Cache static assets with long lifetimes and fingerprinted names. Cache API data where fresh enough.

## Rendering and lists

- Virtualize long lists and large tables. Render only what is visible.
- Memoize expensive rows and avoid re-rendering whole screens for one change.
- Debounce or throttle input handlers that trigger heavy work (search, resize, scroll).
- Move heavy computation off the main thread (workers, background threads).
- Batch DOM or view updates. Avoid layout thrashing (reading and writing layout in a loop).

## Animation

- Animate transform and opacity. Avoid animating width, height, top, left or box-shadow on large areas.
- Keep durations short (see motion tokens in `ios-design-intelligence`). Skip animation for users with reduced motion.
- Do not run many simultaneous animations. Pause them off-screen and in background tabs.

## Network

- Reduce requests and payloads. Compress responses. Request only needed fields and pages.
- Handle slow and flaky connections: timeouts, retries with backoff, offline cache, clear messages.
- Show data sizes and ask before large downloads on cellular.

## Measure

1. Test with CPU and network throttling in browser tools, and on a real mid-range phone.
2. Use field metrics when possible, not only lab runs.
3. Profile before optimizing. Fix the biggest cost first and re-measure.
4. Add a performance budget (bundle size, image weight, load time) and check it in CI when possible.
5. Report numbers with the device and conditions. Do not claim "fast" without a measurement.
