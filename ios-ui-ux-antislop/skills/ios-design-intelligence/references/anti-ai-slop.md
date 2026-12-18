# Anti-AI-slop engine and quality gate

"Slop" is interface produced by default instead of by decision: the layout a model reaches for first. This file lists what to reject, what to do instead, and how to review before finalizing.

## Reject, and replace with a decision

| Slop pattern | Why it fails | Instead |
|---|---|---|
| Generic dashboard: greeting, four stat tiles, a chart, a list | no point of view, no focal point | start from the user's single job; make one thing large and everything else supporting |
| Repetitive card grids | same weight everywhere, no hierarchy | vary scale, use lists with rules, feature one item |
| Purple-blue gradient hero, glow, neon | the "AI look"; poor contrast | flat tonal surfaces; one accent from the theme |
| Gradients as decoration | meaningless emphasis | gradient only to show progress, state or one deliberate hero |
| Rounded everything (24 pt on all things) | removes structure | two radii + capsule; concentric nesting |
| Floating blobs, sparkles, emoji icons, "New ✨" badges | decoration pretending to be content | remove; use real information |
| Mixed icon families, random stroke weights | looks assembled | one family (`icon-system.md`) |
| Three fonts, random sizes, centered paragraphs | no system | two families, the role table in `visual-language.md`, left-aligned text |
| Uneven spacing | unprofessional | spacing scale only |
| Animation on everything | noise, battery, nausea | the job test in `animation-system.md` |
| Fake interactivity: dead buttons, fake progress, simulated success, lorem/placeholder data | dishonest | real handlers or remove; real data or an honest empty state |
| Redundant text and labels ("Welcome to the Dashboard page") | clutter | delete anything that repeats what the layout already says |
| Same component repeated with no reason | template feel | justify each repetition by content, or merge |

## Measurable limits (defaults; override only with a stated reason)

- Typefaces: at most 2 families. Distinct font sizes per screen: at most 6.
- Radii: at most 2 values plus capsule. Spacing: only scale values.
- Accent colors: 1. Gradients per screen: 0 by default, 1 with a purpose.
- Elevation levels in one region: at most 2. Shadows only from `Elevation`.
- Simultaneous attention animations: 1. Text effects per screen: 1.
- Colors, radii, spacing and motion values come from tokens, never literals in views.

## Quality gate (run before finalizing; revise until all are "yes")

**Visual**
1. Does this look intentionally designed rather than generated? Can you name the 2 or 3 decisions that give it character?
2. Is the hierarchy clear in the squint test: one focal point, one primary action?
3. Is the layout distinctive for this product, not interchangeable with any other app?
4. Is the color system consistent, every color tied to a role, contrast verified?
5. Is every piece of text necessary?

**Behavior**
6. Do all interactions work? Every button has a real handler; every state (loading, empty, error, success, offline) exists and is reachable.
7. Is success shown only after confirmation? Can any spinner get stuck?
8. Are all animations meaningful, consistent, interruptible and reduced-motion safe?

**Quality**
9. Accessible: Dynamic Type, VoiceOver, contrast, 44 pt targets, non-gesture alternatives?
10. Honest: is anything claimed as verified that wasn't compiled, run or tested?

## How to run the review

1. Read the result as a user, screen by screen. Note answers to the ten questions, with evidence (a line of code, a screenshot).
2. Run the audit on Swift sources: `python3 scripts/audit_swift.py path/to/Sources` (flags hard-coded colors/radii, fixed font sizes, empty or placeholder handlers, success-after-sleep, emoji used as icons, animations without Reduce Motion handling). It is a heuristic; treat each finding as a prompt to look, and say what you actually checked.
3. Fix confirmed problems; don't merely describe them. Re-run until the findings are resolved or consciously accepted.
4. Report: what passed, what failed and was fixed, what was not verified.

## Review stance

Actively disagree with incorrect implementations. Don't mark something correct because it exists or looks plausible: verify the logic, the interaction and the accessibility. If a handler is empty, an animation never triggers, or a "success" appears without a result, that is a defect to fix, not a note to leave.
