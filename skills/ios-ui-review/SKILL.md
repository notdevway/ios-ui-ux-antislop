---
name: ios-ui-review
description: Review an iPhone app screen, flow, screenshot or UI code and list what to fix, most important first. Use this skill whenever the user asks to review, audit, critique, roast, polish or give feedback on an iOS or mobile app screen, or shares an app screenshot, SwiftUI or React Native or Flutter UI code and asks what is wrong, why it looks off, or whether it follows iOS conventions. Also use it to check a vibe-coded app before shipping.
---

# Review an iPhone UI

Give feedback the way a sharp senior product designer would: specific, ranked, fixable. Don't pad with praise or invent problems.

## What to look at

Ask for (or look at) whatever you have: screenshots, a screen recording description, or code. State what you could and couldn't judge (for example, you can't judge animation or real-device feel from a still image). If given only code, reason from it and say you haven't seen it rendered.

## Review order (stop to fix the big things before the small ones)

1. **Purpose and hierarchy.** Is the screen's job obvious in 3 seconds? One primary action? Does the eye go where it should?
2. **Navigation and structure.** Right pattern (tab, push, sheet, full-screen)? Predictable back/dismiss? Dead ends?
3. **Layout.** Safe areas, margins, spacing consistency, alignment, grouping, behavior on small and large phones, landscape if supported.
4. **Content and copy.** Clear labels, specific verbs, plain-language errors, no placeholder text, no jargon.
5. **Controls and input.** 44 pt targets, keyboard types, autofill, validation, destructive actions, disabled states explained.
6. **States.** Loading, empty, error, offline, long content, zero/one/many items.
7. **Visual design.** Type scale, contrast, color use, icon consistency, dark mode, whether it reads as generic or templated.
8. **Accessibility.** Dynamic Type, VoiceOver labels and order, color-only meaning, Reduce Motion, tap targets.
9. **Platform fit.** Does it behave like iOS? (Standard components, gestures, sheets, system behaviors, permission timing.) For flows, compare against typical iOS patterns, and for store-facing issues note what App Review commonly checks.

## Standing rules

Also check the screen against the ten rules in `ui-screen-rules` and report any that fail with evidence.

## Severity

- **Blocker**: users can't finish the task, content is unreadable/unreachable, accessibility failure on a core path, likely App Review rejection.
- **Major**: confusing hierarchy, wrong navigation pattern, missing states, inconsistent behavior, poor contrast.
- **Minor**: spacing, alignment, copy tweaks, icon weight, polish.
- **Nit**: preference. Include only if cheap and clearly better.

## Output format

Start with a 2 to 3 line verdict (what works, what the biggest problem is). Then a ranked list. For each item:

- **[Severity] Short title.** Where (screen/element).
  - *Why it matters* (one sentence, user impact).
  - *Fix* (concrete: what to change, with a code hint if code was provided).

Cap at roughly 10 items; group repeats ("same spacing issue on 4 screens"). End with the **top 3 changes to make first**. If the user wants fixes applied, apply the blockers and majors first and say what you changed.

## Rules

- Tie each point to a user consequence, not "Apple says so".
- Don't contradict yourself across sections; don't flag something as both fine and broken.
- If something is a deliberate brand choice that costs usability, say so neutrally and give the tradeoff.
- If you can't verify a claim (platform behavior, current App Review rule), say so and point to the current Human Interface Guidelines or App Review Guidelines.
- Use `ios-ui-build` references (checklist) for the detailed conventions when a fix needs them.
- For visual quality, fake functionality, motion and theming, run the quality gate and audit script described in `ios-design-intelligence` (its anti-AI-slop reference).
