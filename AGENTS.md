# Instructions for AI coding agents

When the task involves UI (iOS, web or mobile), read the matching skill in `skills/<name>/SKILL.md` before writing code or feedback, then only the references it points to.

| If the task is... | Use |
|---|---|
| Any screen, page or component you build or change (always) | `ui-screen-rules` |
| A vague, messy or one-line request, or when the person wants it done with little back and forth | `brief-from-messy-request` |
| A new look, palette, type scale or theme | `design-tokens` |
| Text that looks flat or cramped, or choosing fonts | `typography-system` |
| Adding or fixing dark mode | `dark-mode-design` |
| A premium or distinctive iOS look, motion, icons, buttons, anti-slop review | `ios-design-intelligence` |
| Platform behavior and screen construction for iPhone | `ios-ui-build` |
| Reviewing an iPhone screen or UI code | `ios-ui-review` |
| Onboarding, permissions, paywalls, account deletion | `ios-flows` |
| Android screens or a Material 3 theme | `android-material-ui` |
| One codebase for iOS and Android | `cross-platform-mobile-ui` |
| A web page, web app or component | `web-ui-build` |
| A landing page, homepage, waitlist or portfolio | `landing-page-design` |
| A dashboard, admin panel, analytics or KPI view | `dashboard-design` |
| Charts, graphs, tables, KPI cards | `data-visualization` |
| Forms, sign-up, sign-in, checkout fields | `form-ux` |
| Anything searchable, filterable or sortable | `search-and-filter-ux` |
| Structuring a product or deciding where a screen lives | `navigation-and-ia` |
| Settings, preferences, profile or account screens | `settings-and-profile-ux` |
| Telling the person something outside their current task | `notifications-and-feedback` |
| Loading, empty, error, offline or permission states | `ui-states` |
| Button labels, error messages, empty-state text | `ui-copywriting` |
| Adding or choosing icons and images | `icons-and-imagery` |
| International products, translations, Arabic or Hebrew | `i18n-and-rtl-ui` |
| Accessibility review or fix, and before calling UI done | `accessibility-audit` |
| A UX critique, audit or feedback on a design | `ux-heuristic-review` |
| Copy-pasted components or a new UI kit | `design-system-components` |
| Slow, janky or shifting screens | `ui-performance` |
| A premium, luxury, fintech, wallet or high-end clean look | `premium-minimal-ui` |
| Animation, transitions or a more alive interface | `motion-design` |
| Polish for controls, forms and lists | `micro-interactions` |
| Scroll or entrance animation on web pages | `scroll-and-entrance-animation` |
| Navigation transitions between screens or routes | `page-transitions` |
| Animated illustrations, icons, loaders or Lottie files | `svg-and-lottie-animation` |
| Matching an animation seen in a video, gif or page | `recreate-motion-from-reference` |
| Choosing any colors, palettes or gradients, or fixing garish or generic color | `color-palette-recipes` |
| The person describes a vibe or shares reference images | `style-directions` |
| Glassmorphism, liquid glass, translucent bars or layered depth | `glass-and-depth-ui` |
| Bento, widget-style home screens or modular dashboards | `bento-layouts` |
| A tab bar or bottom navigation, or restyling it | `navigation-bar-styles` |
| A hero image, product showcase or a screen that feels empty | `hero-visuals-and-3d` |

Rules that always apply:
- Every control must do something real. No placeholder handlers, fake progress, or success states shown before confirmation.
- Honor Reduce Motion, Dynamic Type and VoiceOver.
- Never claim code compiles, runs or looks correct unless you actually built, ran or inspected it; say what was not verified.
- Before finishing UI work run the matching checks: `node scripts/check_screen.mjs <url>` for web pages, `python3 scripts/audit_swift.py <sources>` for Swift. Fix real findings.
- Choose colors from `color-palette-recipes`: tinted neutrals, one accent, gradients inside one hue family. Never use pure primary colors, neon, rainbow or purple-to-pink gradients. Run `python3 scripts/palette_audit.py <paths>` after changing colors.
