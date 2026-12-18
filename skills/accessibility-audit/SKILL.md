---
name: accessibility-audit
description: Audit and fix accessibility of web, iOS and Android interfaces and return a ranked fix list. Covers keyboard use, focus, screen reader names and roles, contrast, target size, zoom and text scaling, reduced motion, color-only meaning, forms, headings, and live announcements. Use this skill whenever the person asks about accessibility, WCAG, VoiceOver, TalkBack or screen readers, when reviewing a screen for quality, or before you call any interface finished.
---

# Accessibility audit

Accessibility is part of done. Audit by using the interface in the ways people with different needs do, then report what is broken and how to fix it. Do not claim a pass you did not test.

## Method

1. **Keyboard / switch:** reach and operate everything without a pointer. Order follows reading order. Focus is always visible. Nothing traps focus except a modal that releases on close.
2. **Screen reader:** every control has a name, a role and a state. Images have meaningful alternatives or are hidden. Reading order makes sense.
3. **Vision:** contrast, zoom to 200% on web (320px wide reflow), Dynamic Type or font scale at the largest sizes on native, and a check with color removed.
4. **Motion and time:** reduced motion honored, nothing flashes more than three times a second, timeouts are adjustable.
5. **Touch and motor:** targets at least 44px (48dp on Android), spacing between them, no gesture-only actions without a button alternative.
6. **Cognitive:** plain language, consistent navigation, clear errors, no surprise context changes.

## Checklist

| Area | Pass condition |
|---|---|
| Text contrast | 4.5:1 normal, 3:1 large text. Also check disabled-looking text that still carries information |
| Non-text contrast | Control borders, icons and focus rings at least 3:1 |
| Color | Meaning also given by text, icon or shape (errors, status, charts) |
| Focus | Visible ring, logical order, moved into dialogs, returned after |
| Names | Icon buttons labeled. Visible label text is contained in the accessible name |
| Roles | Real buttons, links, headings, lists. Custom controls expose role and state |
| Headings | One page title, no skipped levels, they describe sections |
| Forms | Programmatic labels, errors tied to fields, required state exposed, autofill tokens |
| Zoom / scale | No loss of content or function at 200% zoom or the largest text size |
| Motion | Respects the reduced motion setting. Parallax and autoplay can be stopped |
| Media | Captions for speech, transcripts for audio, no autoplay with sound |
| Status | Loading, success and errors announced without moving focus |
| Language | Page or app language set. Language changes marked |

## Platform notes

- **Web:** prefer native elements. Use ARIA only to fill gaps, and keep it correct (a wrong role is worse than none). Landmarks for regions. `aria-live` for updates. Test with a real screen reader if possible.
- **iOS:** set accessibility labels, traits and hints on custom views. Group related elements. Support Dynamic Type, Bold Text and Reduce Motion. Make sure VoiceOver focus order matches the layout.
- **Android:** set content descriptions, merge semantics for composite items, use `minimumInteractiveComponentSize`, support font scaling and TalkBack traversal order.

## Reporting

Return a ranked list, worst first:

| Severity | Meaning |
|---|---|
| Blocker | Someone cannot complete the task (unreachable control, unlabeled primary button, keyboard trap) |
| Major | Task is possible but hard (low contrast body text, missing error association) |
| Minor | Annoyance or polish (redundant announcement, weak heading structure) |

For each item give: where, what is wrong, who it affects, the concrete fix. End with what you tested (which tools, which settings) and what remains untested.

## Fix order

Blockers first, then everything on the main task path, then the rest. After fixing, re-test the same way you found the problem.
