---
name: web-ui-build
description: Build web interfaces (HTML, CSS, JavaScript, React, Vue, Svelte) that are semantic, responsive, keyboard accessible and complete in every state. Use this skill whenever creating or changing a web page, web app, component or layout, when a page breaks on phones, when buttons are divs, when focus or hover states are missing, or when the person asks for a responsive, clean or professional looking site.
---

# Web UI build

The standing rules in `ui-screen-rules` apply. This skill covers how to construct the page so they hold. For a new look, set tokens first with `design-tokens`.

## Structure

- Start with semantic HTML: `header`, `nav`, `main`, `section`, `footer`, one `h1`, headings in order. Use `button` for actions and `a` for navigation. A clickable `div` is a bug.
- Every input has a visible `label`. Every image has `alt` (empty alt for decoration).
- Set `lang` on the html element and a viewport meta tag.
- Add a visible "skip to content" link on pages with large navigation.

## Layout

- Mobile first: write the phone layout, then widen with `min-width` media queries (about 640, 1024, 1280).
- Use CSS grid for page and card layouts, flex for rows of controls. Use `gap`, not margins between siblings.
- Content width: cap text blocks near 65ch, app content near 1200px, and center them.
- Never fix widths in px for containers. Use `max-width`, `%`, `fr`, `clamp()`.
- Use `min-height: 100dvh` for full-height areas, not `100vh`, so mobile browser bars do not cut content.
- No horizontal scrolling at 320px width. Long words and URLs wrap with `overflow-wrap: anywhere`.
- Fluid type is fine (`clamp(1rem, 0.9rem + 0.5vw, 1.125rem)`), but body never goes under 16px.

## Interactive states (all of them)

Every interactive element has default, hover, `:focus-visible`, active, disabled, and loading where it can wait.

- Focus ring: at least 2px, 3:1 against its surroundings, never `outline: none` without a replacement.
- Hover is an enhancement only. Anything revealed on hover must also be reachable by keyboard and touch.
- Disabled controls explain why when it is not obvious.
- Buttons that submit show loading immediately and block double submits.
- Touch targets at least 44px, with space between neighbors.

## Components that go wrong

| Component | Do |
|---|---|
| Modal | Focus moves in, stays trapped, Escape closes, focus returns to the trigger. Prefer the native `dialog` element |
| Menu / dropdown | Opens with button, arrow keys move, Escape closes. Do not hide it on blur before a click lands |
| Tabs | Arrow keys switch, only active panel is visible |
| Tooltip | Not the only place for essential information. Appears on focus too |
| Table | Real `table` markup. On phones scroll the table inside its own container or restack rows |
| Icon button | Has an accessible name (`aria-label`) and a 44px box |
| Toast | Announced with `role="status"`, stays long enough to read, has no required action |

## Images and media

- Set `width` and `height` (or `aspect-ratio`) to avoid layout shift. Lazy-load below the fold.
- Serve modern formats and sensible sizes. A hero image is not 4MB.
- Never put essential text inside an image.

## Dark mode and motion

- Colors from tokens, with a `prefers-color-scheme` override. Set `color-scheme` so form controls match.
- Wrap non-essential animation in a `prefers-reduced-motion: no-preference` block. Animate `transform` and `opacity`, not layout properties.

## Frameworks

- Keep components small, with props for variants, not copy-pasted markup.
- State lives in the lowest common parent. Derive values instead of syncing them.
- Handle loading, empty and error in every data component (see `ui-states`).
- Do not add a UI library the project does not already use unless asked.

## Before you finish

1. Open it at 320, 768 and 1280 widths and look for overflow and clipped text.
2. Tab through the whole page. Can you see where you are and reach everything?
3. Run `node scripts/check_screen.mjs` on the page if the checker is available (it measures tap targets, text size, contrast and overflow in a real browser).
4. Say what you verified and what you did not.
