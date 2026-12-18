---
name: scroll-and-entrance-animation
description: Build scroll-triggered reveals, staggered entrance animations, sticky and parallax effects, progress indicators and hero sequences on the web that stay smooth, accessible and non-annoying. Use this skill whenever a page needs reveal on scroll, entrance sequences, parallax, scroll-linked effects, animated counters or storytelling sections, or when scroll animation feels janky, delays content or hides it from users.
---

# Scroll and entrance animation

Entrance motion should add polish without ever hiding content or slowing reading. Content must be visible and usable with no JavaScript, no animation and reduced motion. Principles live in `motion-design`.

## Ground rules

- Start from the finished, visible layout. Add animation as an enhancement on top.
- Reveal only transform and opacity. Small distances (12-24px) and short durations (350-600ms, ease-out).
- Animate each element once on first view. Do not replay on every scroll pass.
- Never hide important text, prices or buttons behind a long reveal. Primary content is visible within a fraction of a second.
- Do not run scroll animations that move the page itself or hijack the scroll wheel.

## Reveal on scroll (pattern)

Use IntersectionObserver, not a scroll listener.

```js
const els = document.querySelectorAll('[data-reveal]');
if (matchMedia('(prefers-reduced-motion: no-preference)').matches && 'IntersectionObserver' in window) {
  document.documentElement.classList.add('motion-ok');
  const io = new IntersectionObserver((entries) => {
    entries.forEach((e) => {
      if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); }
    });
  }, { threshold: 0.15, rootMargin: '0px 0px -8% 0px' });
  els.forEach((el) => io.observe(el));
}
```

```css
.motion-ok [data-reveal]{opacity:0;transform:translateY(16px);transition:opacity .5s ease-out,transform .5s ease-out}
.motion-ok [data-reveal].is-in{opacity:1;transform:none}
```

Because the hidden state is applied only when motion is allowed and the script ran, users without either still see everything.

## Stagger

- Set a custom property per child (`--i`) and use `transition-delay: calc(var(--i) * 50ms)`.
- Cap the total delay near 400ms. For long lists, stagger only the first screenful.
- Animate groups, not every word, unless the headline is the single hero moment.

## Hero sequences

- Order: headline, supporting text, primary button, then the visual. Whole sequence under about 1.2 seconds.
- Show the headline immediately if it is the largest contentful element. Fade or slide it only subtly.
- Product visuals may float in or build up, but the page layout must not shift as they load (reserve space).

## Scroll-linked effects

- Prefer CSS scroll-driven animations or a light library where supported, with a static fallback.
- Parallax: small offsets only, applied to decorative layers, disabled for reduced motion and on small or low-power devices.
- Sticky sections that change as you scroll need a clear way to skip, and must work with keyboard and screen readers.
- A thin reading-progress bar is fine. Do not animate large elements continuously.

## Counters and numbers

- Count up only for hero stats, once, from 0 to the final value in under 1.5 seconds. Show the final value to screen readers immediately (use an `aria-label` or a visually hidden final value).
- Use tabular figures so the width does not jitter.

## Performance checklist

- Observe elements with IntersectionObserver and unobserve after reveal.
- Avoid layout-triggering properties and heavy filters or blurs on scroll.
- Test on a throttled CPU. Aim for steady 60fps scrolling.
- Provide fixed dimensions for media to avoid shifts while animating.

## Accessibility checklist

1. With reduced motion on, nothing moves, everything is visible.
2. Tab order and reading order do not depend on animation.
3. Focus is never lost or hidden by an animated element.
4. Text contrast is measured on the final state, and not worse mid-animation for long.
