# Dashboard animations

Dashboards are used repeatedly and under time pressure, so motion must **explain or confirm, never delay**. The job test, tokens and reduced-motion policy come from `animation-system.md` in the `ios-design-intelligence` skill (if installed); the same numbers are repeated here as CSS custom properties (`scripts/validate_repo.py` checks they match).

Rules: (1) an animation has a job (orient, confirm, guide attention, express once, wait); (2) nothing blocks input, since controls stay clickable while anything animates; (3) entrances play once per page load, never on every data refresh; (4) only `transform` and `opacity` for anything frequent; (5) every effect has a reduced-motion version; (6) no more than one attention-grabbing animation at a time.

## Tokens

```css
:root {
  --dur-micro: 0.18s;       /* press, hover, small toggles */
  --dur-standard: 0.3s;     /* most state changes */
  --dur-emphasized: 0.45s;  /* sidebar, panels, chart draw */
  --ease-out: cubic-bezier(0.2, 0.7, 0.2, 1);   /* entrances */
  --ease-in: cubic-bezier(0.4, 0, 1, 1);        /* exits: use 0.7 x the entrance duration */
  --stagger: 0.05s;         /* per item */
  --stagger-max: 0.6s;      /* total spread cap, however many items */
}
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important; animation-delay: 0s !important;
    animation-iteration-count: 1 !important; transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```
In JS read `matchMedia("(prefers-reduced-motion: reduce)").matches` and jump to the final state instead of animating.

## Recipes

### Entrance (stagger, once, capped)
Job: show structure arriving, nothing more. Set `--i` (index) and `--n` (count) per item; the spread never exceeds `--stagger-max`.
```css
.reveal { opacity: 0; transform: translateY(8px); animation: rise var(--dur-standard) var(--ease-out) forwards;
  animation-delay: calc(var(--i, 0) * min(var(--stagger), var(--stagger-max) / max(var(--n, 1) - 1, 1))); }
@keyframes rise { to { opacity: 1; transform: none; } }
```
Apply to at most about 8 top-level blocks. Don't re-trigger on refresh or tab switch.

### Sidebar open/close and mobile drawer
- Desktop: collapse between full (about 232 px) and an icon rail (about 64 px). Animate the sidebar `width` (`transition: width var(--dur-emphasized) var(--ease-out)`); fade labels (`opacity`) and don't animate their layout. The main area is `flex: 1; min-width: 0`. Width animation re-lays out neighbors, so keep it short and put `contain: layout` on heavy panels.
- Phone: the sidebar becomes an off-canvas drawer moved with `transform: translateX()` plus a scrim fade; set `inert` on the page behind while open and restore focus to the trigger on close.
- Toggle button: `aria-expanded`, `aria-controls`, visible label or `aria-label`. Persist the user's choice only if storage is available.

### Animated navigation indicator and tabs
Move **one** indicator element instead of toggling backgrounds.
```js
function moveIndicator(indicator, target, axis = "y") {      // the container must be position: relative
  if (!target || !target.offsetParent) return;                // hidden targets have no layout yet
  if (axis === "y") { indicator.style.transform = `translateY(${target.offsetTop}px)`; indicator.style.height = target.offsetHeight + "px"; }
  else { indicator.style.transform = `translateX(${target.offsetLeft}px)`; indicator.style.width = target.offsetWidth + "px"; }
}
```
```css
.indicator { position: absolute; transition: transform var(--dur-standard) var(--ease-out), width var(--dur-standard) var(--ease-out), height var(--dur-standard) var(--ease-out); }
```
Tabs use `role="tablist" / tab / tabpanel`, `aria-selected`, arrow-key navigation, and panels switch immediately (cross-fade at most). The indicator animates; the content doesn't make people wait.

### Number count-up
Job: draw the eye to a changed headline figure **once**. Not for values that refresh often or amounts a person is about to confirm.
```js
const easeOutCubic = (t) => 1 - Math.pow(1 - Math.min(1, Math.max(0, t)), 3);
function countUp(el, to, { from = 0, duration = 450, format = (n) => n.toLocaleString() } = {}) {
  if (matchMedia("(prefers-reduced-motion: reduce)").matches) { el.textContent = format(to); return; }
  const start = performance.now();
  const tick = (now) => {
    const t = (now - start) / duration;
    el.textContent = format(t >= 1 ? to : from + (to - from) * easeOutCubic(t));   // ends exactly on `to`
    if (t < 1) requestAnimationFrame(tick);
  };
  requestAnimationFrame(tick);
}
```
Use `font-variant-numeric: tabular-nums` so digits don't jitter. Screen readers: render the final value in a visually hidden element and mark the animated one `aria-hidden="true"` so they don't hear 60 intermediate numbers. (The algorithm is tested in `tests/algorithms.test.mjs`.)

### Chart drawing
```svg
<path class="line" d="..." pathLength="1" fill="none" stroke="currentColor" />
```
```css
.line { stroke-dasharray: 1; stroke-dashoffset: 1; animation: draw var(--dur-emphasized) var(--ease-out) forwards; }
@keyframes draw { to { stroke-dashoffset: 0; } }
.area { opacity: 0; animation: fade var(--dur-standard) var(--ease-out) calc(var(--dur-emphasized) * 0.6) forwards; }
.bar  { transform-origin: bottom; transform-box: fill-box; transform: scaleY(0); animation: grow var(--dur-standard) var(--ease-out) forwards; animation-delay: calc(var(--i) * 0.03s); }
@keyframes grow { to { transform: none; } } @keyframes fade { to { opacity: 1; } }
```
Draw once on first view. Labels and axes are visible immediately; only the data mark animates. Under reduced motion the final chart appears.

### Progress indicators
Determinate: `<progress>` or a bar whose fill uses `transform: scaleX(value)` with `transform-origin: left` and `transition: transform var(--dur-standard)`. **Give the fill `display: block`**: an inline `<span>` silently ignores `height` and `transform`, which leaves an empty bar; add `role="progressbar"` and `aria-valuenow` if not using `<progress>`. Indeterminate: a moving segment (transform only). Show it right away (rule 4) and replace it in place with the result.

### Expand and collapse
```css
.collapse { display: grid; grid-template-rows: 0fr; transition: grid-template-rows var(--dur-standard) var(--ease-out); }
.collapse[data-open="true"] { grid-template-rows: 1fr; }
.collapse > .inner { overflow: hidden; min-height: 0; }
```
Toggle `data-open`, `aria-expanded` on the button, and `inert` on the collapsed content so hidden controls leave the tab order. This animates layout height, so use it for small regions.

### Interactive data visualization
Pointer move updates a crosshair and tooltip (throttle with `requestAnimationFrame`). Every pointer interaction has a **keyboard** equivalent (arrow keys move between points, Esc dismisses) and a **touch** equivalent (tap to pin). Tooltips use `transform` to move, never layout. Legend items toggle series with `aria-pressed`. Highlight on hover by fading others to about 0.35 opacity, not by redrawing.

### Hover and press feedback
```css
@media (hover: hover) { .btn:hover { background: var(--hover); } }
.btn { transition: background var(--dur-micro), transform var(--dur-micro); }
.btn:active { transform: scale(0.98); }
:focus-visible { outline: 2px solid var(--focus); outline-offset: 2px; }
```
Hover-only affordances are never the only way to reveal something (touch has no hover).

### Loading skeletons
Same dimensions as the final content so nothing jumps. Shimmer by moving a gradient pseudo-element with `transform: translateX()`; under reduced motion the skeleton is static. Show it immediately (rule 4) and swap in place when data arrives. Always include an error state with Retry; a skeleton never loads forever.

### Smooth content updates
- Update only the cells that changed; give them a one-time highlight (`background` fade, about `--dur-emphasized`).
- Never replay entrances or count-ups on every poll.
- Chart updates: interpolate data points in JS over `--dur-standard`, or cross-fade the mark; don't rebuild the SVG each tick.
- Announce meaningful changes with a single `aria-live="polite"` summary, not every cell.

## Performance and usability checklist

- [ ] Only `transform` and `opacity` animate frequently; no animated `box-shadow`, `filter: blur`, or large layout properties except small, short disclosures.
- [ ] At most about 8 elements stagger; the total spread is capped.
- [ ] Nothing blocks clicks, typing or scrolling while animating.
- [ ] `will-change` only on the one or two elements currently animating, removed after.
- [ ] Reduced motion tested: no movement, final content visible, nothing missing.
- [ ] Measured in a real browser performance profile if you claim it is smooth.
