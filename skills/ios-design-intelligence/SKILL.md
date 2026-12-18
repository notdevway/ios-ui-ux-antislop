---
name: ios-design-intelligence
description: Design and build premium, original, native-feeling iPhone interfaces with intentional motion, a real color system, subtle depth, consistent icons, working buttons and honest loading, login and checkout states. Use this skill whenever the user asks for a polished, premium, editorial, vintage-modern or distinctive iOS or mobile app UI, animations or micro-interactions, text animations, a button or icon system, theming or dark mode, a login, signup or checkout flow, loading and processing states, or says an app looks generic, templated or AI-generated. Also use it to review an interface for visual quality and fake functionality before shipping.
---

# iOS Design Intelligence

Produces interfaces that look deliberately designed and behave truthfully. It adds a **design layer** on top of the platform conventions in the sibling skills:

| Need | Go to |
|---|---|
| Platform behavior: navigation, safe areas, Dynamic Type, controls, checklist | `ios-ui-build` |
| Review a screen and rank fixes | `ios-ui-review` |
| Flow planning and App Store policy notes (onboarding, permissions, paywall, account deletion) | `ios-flows` |
| Visual identity, motion, icons, buttons, processing, auth, checkout, depth, anti-slop | **this skill** |

Where they overlap, the platform conventions win on **behavior** (swipe-back, Dynamic Type, safe areas, 44 pt targets). This skill decides **look and feel** within those limits.

## Non-negotiables (these override style)

1. **Every control does something real**, or it is visibly disabled, or it is not there. No decorative buttons, no placeholder handlers, no fake data presented as real.
2. **Success is shown only after confirmation.** Login success = verified response from the auth server. Payment success = confirmation from the payment provider and the order system. Never set a success state from a timer or from the tap itself.
3. **Loading always resolves.** Every async action has a duplicate-submit guard, a timeout or cancel path, an error state, and a way back to a usable UI.
4. **Motion has a purpose and a reduced-motion version.** Nothing animates just because it can.
5. **Accessible by default**: Dynamic Type, VoiceOver, contrast, Reduce Motion/Transparency, not color-only meaning.
6. **Free and original.** System fonts, SF Symbols through the system API, or openly licensed assets whose license you checked. No paid libraries, assets or APIs. Never copy Apple's logos, proprietary assets or exact screens.
7. **Apply the ten standing rules** in `ui-screen-rules` (44 pt targets, 16 px body and fields, spacing hierarchy, immediate progress, grouping, 4.5:1 contrast, and so on) to every screen.
8. **Say what you verified.** Don't claim code compiles, animates correctly, or passed review unless it was actually built, run or inspected.

## Workflow

1. **Brief (2 minutes).** One sentence for the product, the user, and the screen's single job. If the user gave nothing, state assumptions and proceed.
2. **Direction.** Pick or adapt a theme (`references/color-system.md`, `themes/`), a type pairing and spacing/radius scale (`references/visual-language.md`). Write the tokens down before drawing screens.
3. **Structure.** Choose navigation and layout for the job (`references/ux-patterns.md`, plus `ios-ui-build`). Make the hierarchy explicit: one focal point, three emphasis levels.
4. **Build with tokens only.** Colors, radii, spacing, elevation and motion come from the token set, never ad-hoc values.
5. **Wire behavior truthfully.** Buttons (`button-system.md`), async work (`processing-states.md`), auth (`authentication-ux.md`), payments (`checkout-ux.md`). Business logic lives outside views.
6. **Add motion last, sparingly** (`animation-system.md`, `text-animations.md`, `motion-patterns.md`). Start from "what would be missing if this animation were removed?".
7. **Quality gate** (`references/anti-ai-slop.md`). Run the questions and the audit script; revise until it passes. Report remaining gaps honestly.

## Reference map (read only what the task needs)

- Look and feel: `visual-language.md`, `color-system.md`, `depth-3d.md`, `icon-system.md`
- Motion: `animation-system.md` (rules, tokens), `text-animations.md` (catalog), `motion-patterns.md` (transitions, gestures, micro-interactions, loading animations)
- Behavior: `button-system.md`, `processing-states.md`, `authentication-ux.md`, `checkout-ux.md`
- Screens and quality: `ux-patterns.md`, `accessibility.md`, `anti-ai-slop.md`
- Worked examples: `examples/login.md`, `examples/checkout.md`
- Themes (verified contrast): `themes/*.json`

## Deliverable format

When building: the code, plus a short note listing (a) tokens used, (b) which states exist for each interactive element, (c) what was **not** verified (compiled, run on device, VoiceOver pass, etc.). When reviewing: ranked findings per `ios-ui-review`, plus a pass/fail on the quality gate.

## Version caution

Swift and SwiftUI APIs and Apple guidelines change. Snippets here target iOS 17 unless marked (some need iOS 18) and were not compiled in the environment where this skill was written. Confirm APIs and policies against current Apple documentation before relying on them.
