---
name: landing-page-design
description: Design and write landing pages, product pages, portfolio sites and marketing home pages that look intentional and convert without generic AI patterns. Covers hero, section order, calls to action, proof, pricing, FAQ, footer, visual direction and mobile layout. Use this skill whenever the person asks for a landing page, homepage, marketing site, waitlist page, app promo page, portfolio or launch page, or when a page looks like a template full of identical cards and gradients.
---

# Landing page design

A landing page has one job: get one kind of visitor to take one action. Decide both before writing anything. Build with `web-ui-build` and `design-tokens`; write the words with `ui-copywriting`.

## Decide first (one line each)

1. Who is the visitor and what do they want?
2. What is the single action (join waitlist, start trial, book a call, download)?
3. What stops them (price, trust, effort, not understanding it)?
4. What is the one-sentence promise?

## Section order

Use only the sections the goal needs, in roughly this order.

| Section | Job | Rule |
|---|---|---|
| Hero | Say what it is, who it is for, the outcome, and give the action | Headline names the outcome in plain words. One primary button. A real product visual beside or below |
| Proof strip | Reduce doubt fast | Real logos, numbers or quotes only. If you have none, omit the strip |
| How it works | Show effort is small | Three steps at most, each with a concrete noun and verb |
| Benefits or features | Connect features to outcomes | Lead with the outcome, support with the feature. Vary the layout, not eight equal cards |
| Detail or demo | Let skeptics verify | Screenshot, short video, interactive sample |
| Pricing | Remove uncertainty | Show the real price, what is included, one recommended plan |
| FAQ | Answer the objections you found in step 3 | Real objections, short answers |
| Final call to action | Repeat the action | Same wording as the hero button |
| Footer | Trust and navigation | Contact, legal, social |

## Hero rules

- Headline: 6-12 words, outcome first, no buzzwords ("revolutionize", "seamless", "next-gen").
- Subheadline: one or two sentences saying how.
- One primary action, one optional quiet secondary action.
- Show the actual product or result above the fold. Abstract blobs and stock people do not explain anything.
- Navigation stays small: logo, three or four links, one action button.

## Visual direction

Choose the direction with `style-directions`, the palette with `color-palette-recipes` and the focal image with `hero-visuals-and-3d`.

- Pick one idea (editorial, technical, warm, bold) and carry it through type, color and imagery.
- One accent color. Large, confident type. Generous spacing between sections (64-120px on desktop).
- Alternate section layouts (text left, visual right, then full width, then a grid) so the page has rhythm.
- Use real screenshots, real data and real photography when available. Draw simple illustrations in the same style rather than mixing sources.
- Motion: subtle reveal on scroll, nothing that blocks reading, off with reduced motion.

## Never do these

- Invented testimonials, user counts, logos, ratings, press mentions or "as seen in". If there is no proof, say less.
- Fake urgency (countdowns that reset, "only 3 left") without a real reason.
- Three identical cards with an emoji, a bold two-word title and a vague sentence, repeated for every section.
- A purple-blue gradient hero with a floating glass card as the whole design.
- Several competing buttons of equal weight.
- Lorem ipsum or placeholder links that go nowhere.
- Cookie banners, chat widgets or popups that cover the hero on load.

## Mobile

- Design the phone view first: hero text, then the visual, then the button, all inside the first screen when possible.
- The primary button can stick to the bottom on long pages if it does not hide content.
- Sections stack in reading order. Tables become cards or scroll inside a container.
- Test at 360px width and with the keyboard open for forms.

## Performance and basics

- Largest image sized and compressed, text visible without waiting for fonts (system font fallback).
- Title, description and share image set. One `h1`.
- Every button and link does what its label says. Check forms actually submit or say honestly that the backend is not connected.
