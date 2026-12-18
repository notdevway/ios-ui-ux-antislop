---
name: brief-from-messy-request
description: Turn a messy, vague, typo-filled, mixed-language or one-line request into a clear working brief and build it with as few tokens and questions as possible. Use this skill whenever the request is short, unclear, rambling or written in a mix of languages, when the person says to just do it, make it good, or keep it cheap, and whenever you are tempted to ask several clarifying questions or write a long plan before doing any work.
---

# Messy request to brief

People rarely write specs. Read the intent, fill the gaps with sensible defaults, build, and let the person correct you. Questions and plans cost more than a wrong first draft that is easy to adjust.

## Procedure

1. **Read for intent, not wording.** Ignore typos, slang and language mixing. Find the verb (build, fix, redesign, review), the thing (screen, page, app, flow) and any hard constraint (platform, stack, deadline, "don't touch X").
2. **Fill gaps with defaults** from the table below. Never ask about something a default can cover.
3. **State the brief in one or two lines**, then start. Example: "Assuming: SwiftUI iPhone app, light and dark, one screen, no backend. Building now."
4. **Ask at most one question**, and only when a wrong guess would waste the whole build (for example two incompatible platforms) or touch something destructive. Offer your default inside the question so a one-word answer works.
5. **Build in one pass.** Read only the skills that match (see routing), then produce the work.
6. **Verify with the cheapest real check** (run it, lint it, measure it) and say what you did not check.
7. **Reply short:** what you made, the assumptions, how to change them. No restating the request, no recap of steps.

## Defaults when the request is silent

| Missing | Default |
|---|---|
| Platform | Infer from files and wording. Otherwise web, responsive, phone first |
| Stack | What the project already uses. Otherwise plain HTML, CSS and JS for web, SwiftUI for iPhone, Jetpack Compose for Android |
| Look | Pick one direction from `style-directions` and its palette from `color-palette-recipes`. Calm, high contrast, one accent, system fonts, light and dark. Never default to purple or pink gradients, neon or primary colors |
| Scope | The one screen or feature named. No extra pages, settings or auth |
| Data | Realistic sample data in one clearly named place, never presented as real |
| Language | The language of the interface text already in the project, else the language the person wrote in |
| Quality bar | Ten rules from `ui-screen-rules` always apply |

## Token economy

- Do not re-read files you already have. Do not print large files back.
- Do not write planning documents, option lists or "approaches" unless asked.
- Load a reference file only when the task needs the detail inside it.
- Prefer editing the existing code over regenerating whole files.
- One small working version beats three half-built options.
- If the person later adds detail, change only what that detail affects.

## Routing

| The request is about | Read |
|---|---|
| Any screen or component | `ui-screen-rules` |
| A vibe or reference images (premium, modern, glass, dark, playful but classy) | `style-directions`, `color-palette-recipes` |
| iPhone UI, SwiftUI | `ios-ui-build`, then `ios-design-intelligence` for a distinctive look |
| Android UI | `android-material-ui` |
| Web page or web app | `web-ui-build`, plus `design-tokens` for a new look |
| Marketing or product landing page | `landing-page-design` |
| Dashboard, admin or analytics | `dashboard-design`, plus `data-visualization` for charts |
| Forms, sign-up, checkout fields | `form-ux` |
| Loading, empty, error or offline behavior | `ui-states` |
| Button labels, errors, empty-state text | `ui-copywriting` |
| Reviewing an existing screen | `ios-ui-review` (iPhone) or `accessibility-audit` |
| Multi-step flows, onboarding, paywalls | `ios-flows` |

## Reading a messy request

- "make it look good" means apply the defaults above and the anti-slop checks, not ask what good means.
- "like X but better" means keep X's structure and fix its weakest points (contrast, spacing, states).
- "fix it" with no detail means reproduce the problem first, then fix the cause, then say what was wrong.
- "make it fast / cheap / simple" is a scope instruction: fewer features, fewer files, less explanation.
- A list of unrelated asks is a queue. Do them in order, report each in one line.
- Contradictions: follow the most recent instruction, mention the conflict once.
