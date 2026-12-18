---
name: ux-heuristic-review
description: Review any interface, prototype, screenshot or flow for usability problems on any platform and return a ranked, actionable findings list. Uses task-based walkthroughs and a heuristic checklist covering visibility, feedback, error prevention, consistency, control, recognition and efficiency. Use this skill whenever the person asks for a UX review, critique, audit or feedback on a design, when a screen feels off but nobody can say why, or before shipping a flow.
---

# UX heuristic review

Review with tasks, not opinions. Walk through what a real person tries to do, note where they would hesitate, fail or give up, and rank by impact. For iPhone-specific review see `ios-ui-review`; for accessibility depth see `accessibility-audit`.

## Process

1. **Define the person and the top three tasks** (for example: sign up, find a product, pay). If unknown, infer them and say so.
2. **Walk each task step by step**. At each screen ask: what is the goal here, what do I see, what do I do, what happens?
3. **Record findings** with evidence: the screen, the element, the observed problem.
4. **Rate** each finding by severity and effort.
5. **Report** a ranked list and the few changes that fix the most.

## Heuristics

| Heuristic | Ask |
|---|---|
| Visibility of status | Do I know where I am, what is loading, what just happened? |
| Match with the real world | Does the language and order match how I think about it? |
| Control and freedom | Can I undo, cancel, go back, skip? |
| Consistency | Do the same things look and behave the same across screens and with platform norms? |
| Error prevention | Are mistakes made hard (defaults, constraints, confirmations for destructive actions)? |
| Recognition over recall | Is what I need visible or easy to find, not memorized? |
| Flexibility and efficiency | Are there shortcuts, defaults and saved choices for frequent use? |
| Minimal design | Is every element earning its place? Is the main action obvious? |
| Error recovery | Do errors say what happened and how to fix it (see `ui-copywriting`)? |
| Help | Is help available at the point of need, short and searchable? |

Add the standing rules in `ui-screen-rules` and a state check from `ui-states` (loading, empty, error, offline).

## Severity

| Level | Meaning | Action |
|---|---|---|
| Critical | Blocks a main task or causes data loss or money loss | Fix before release |
| Major | Many people struggle or fail at a main task | Fix soon |
| Minor | Slows or annoys, workaround exists | Schedule |
| Polish | Cosmetic or rare | When convenient |

## Report format

Start with a two-line verdict: can the main tasks be completed and what is the biggest risk. Then list findings, worst first:

1. **Title**: severity, where it happens.
2. **What is wrong** and who it affects, with the evidence.
3. **Fix**: a specific change, not "improve the design".

End with: what you reviewed, what you could not check (real data, real devices, real users), and the top three changes to make first.

## Rules for the reviewer

- Describe the problem, then the fix. Do not rewrite the whole design unless asked.
- Praise what works in a line or two so it is not accidentally removed.
- Do not invent user research. State that this is an expert review and that testing with five real users would confirm it.
- Separate taste ("I prefer") from problems ("a person will miss this button because it has 2:1 contrast").
- Check at least a phone width and a desktop width if the product is responsive.

## Quick signals of trouble

- Two or more competing primary buttons.
- A form with no visible progress or no way back.
- Dead ends: empty states, errors or confirmations with no next step.
- Labels that need explanation.
- Important content below a large decorative area.
- Controls that look tappable but are not, or the reverse.
