# iOS ui-ux-antislop

Design skills that stop AI coding agents from producing generic, templated, half-working interfaces. They steer agents toward native-feeling iPhone and Android UI, clean web pages, compact and distinctive dashboards, honest loading, login and checkout behavior, accessible and international interfaces, and a measurable quality gate, and they ship the tools to check the result.

There is **one canonical copy of every skill** (`skills/<name>/SKILL.md`, in the open skills format). Nothing is forked per platform: Claude Code gets it as a plugin, other agents get the same folders copied or linked into the directory they read.

## Quick start

1. Install (pick one):
   - Claude Code: `/plugin marketplace add notdevway/ios-ui-ux-antislop` then `/plugin install ios-ui-ux-antislop@ios-ui-ux-antislop`
   - Any other agent: `git clone https://github.com/notdevway/ios-ui-ux-antislop && cd ios-ui-ux-antislop && bash scripts/install.sh --target agents --scope user`
2. Ask for what you want in plain words, even a messy one-liner. Examples:
   - "make an iPhone screen for tracking my plants, premium and calm"
   - "dark dashboard for sales, bento style"
   - "landing page for my app, no generic AI look"
3. The agent picks the matching skills, builds, then checks its own work with the bundled checkers.

The repository contains **no third-party fonts, icons, images or code**. Everything is original text, scripts and sample artwork. The iOS skills tell agents to use the system font and the system icon API at build time, so nothing from a platform vendor is copied into this repository or needs to be redistributed with it.

## What the skills change

The same request, built twice: once the way an unguided agent usually does it, and once following the skills. The failing-check counts come from `scripts/check_screen.mjs`, which measures tap targets, text size, contrast and overflow in a real browser.

**A native-feeling iPhone screen** (`ui-screen-rules`, `ios-ui-build`, `ios-design-intelligence`)

![iPhone plant list without and with the skills](docs/images/compare-ios.png)

**A premium look** (`premium-minimal-ui`, `design-tokens`, `typography-system`, `motion-design`): soft light, large type, black pill actions, one accent, one illustration per screen. The app name and artwork are original sample content.

![Three premium-style wallet screens: welcome, create, home](docs/images/premium-showcase.png)

**Style directions** (`style-directions`, `color-palette-recipes`, `bento-layouts`, `glass-and-depth-ui`, `hero-visuals-and-3d`, `navigation-bar-styles`): a catalog of premium looks with verified palettes, so results do not drift into neon, purple-to-pink or rainbow colors. All sample apps, names and artwork below are original.

![Dark bento dashboard](docs/images/style-dark-bento.png)

![Sage commerce, product page, pastel wellness and monochrome glass](docs/images/style-phones.png)

![Eight bottom navigation styles](docs/images/nav-styles.png)

**A form** (`form-ux`, `ui-copywriting`)

![Sign-up form without and with the skills](docs/images/compare-form.png)

**A landing page** (`landing-page-design`, `design-tokens`, `typography-system`)

![Landing page without and with the skills](docs/images/compare-landing.png)

**A dashboard** (`dashboard-design`, `data-visualization`): compact, information-dense, readable on a phone.

![Dashboard on desktop](docs/images/dashboard-desktop.png)

<img src="docs/images/dashboard-phone.png" alt="The same dashboard on a phone" width="260">

These are HTML illustrations of the rules, not screenshots of a shipping app. The sources are in `examples/gallery/` (before and after pairs and the premium screens) and `examples/dashboard/`, so you can open them, run the checker yourself and compare.

## Skills

| Skill | Use it for |
|---|---|
| [`ui-screen-rules`](skills/ui-screen-rules) | Ten standing rules for every screen (44 px targets, 16 px text, spacing, progress, grouping, contrast) plus a seven-law review lens. |
| [`brief-from-messy-request`](skills/brief-from-messy-request) | Turn a messy or one-line request into a working brief and build it with few tokens and few questions. Routes to the right skill. |
| [`design-tokens`](skills/design-tokens) | Color roles, type scale, spacing, radius, elevation and dark mode defined once before building. |
| [`typography-system`](skills/typography-system) | Font choice, scale, weights, line length, numerals and readable hierarchy. |
| [`dark-mode-design`](skills/dark-mode-design) | Dark mode and multi-theme design: surfaces, color, imagery, switching without flash. |
| [`ios-design-intelligence`](skills/ios-design-intelligence) | The iOS design layer: visual language, contrast-verified themes, depth, motion, icons, buttons, processing states, login and checkout. |
| [`ios-ui-build`](skills/ios-ui-build) | iPhone platform behavior: navigation, layout, type, controls, states and SwiftUI patterns, with React Native and Flutter mappings. |
| [`ios-ui-review`](skills/ios-ui-review) | Review a screen, screenshot or code and get a ranked fix list. |
| [`ios-flows`](skills/ios-flows) | Flow planning and store-policy notes: onboarding, permissions, paywalls, account deletion. |
| [`android-material-ui`](skills/android-material-ui) | Android screens in Jetpack Compose and Material 3: navigation, theme, adaptive layout, accessibility. |
| [`cross-platform-mobile-ui`](skills/cross-platform-mobile-ui) | React Native and Flutter apps that feel right on both iPhone and Android. |
| [`web-ui-build`](skills/web-ui-build) | Semantic, responsive, keyboard-accessible web UI with every interactive state. |
| [`landing-page-design`](skills/landing-page-design) | Landing pages: hero, section order, proof, pricing and anti-template rules. |
| [`dashboard-design`](skills/dashboard-design) | Compact, information-dense, art-directed dashboards with purposeful animation and responsive layouts. |
| [`data-visualization`](skills/data-visualization) | Honest, readable charts, tables and KPI cards, including dense and mobile layouts. |
| [`form-ux`](skills/form-ux) | Labels, keyboards, autofill, validation timing, multi-step forms and checkout. |
| [`search-and-filter-ux`](skills/search-and-filter-ux) | Search boxes, suggestions, results, filters, sorting and no-results states. |
| [`navigation-and-ia`](skills/navigation-and-ia) | Information architecture and navigation patterns, labels, deep links and back behavior. |
| [`settings-and-profile-ux`](skills/settings-and-profile-ux) | Settings, account, privacy, security and destructive actions. |
| [`notifications-and-feedback`](skills/notifications-and-feedback) | Toasts, banners, dialogs, push, email, badges and permission timing. |
| [`ui-states`](skills/ui-states) | Loading, empty, error, offline, partial and permission-denied states for every data view. |
| [`ui-copywriting`](skills/ui-copywriting) | Buttons, errors, empty states, confirmations and permission prompts in plain words. |
| [`icons-and-imagery`](skills/icons-and-imagery) | Icon sets, illustration, photography, avatars and alt text. |
| [`i18n-and-rtl-ui`](skills/i18n-and-rtl-ui) | Many languages and regions: text expansion, right-to-left, formats, names, addresses. |
| [`accessibility-audit`](skills/accessibility-audit) | Keyboard, screen reader, contrast, zoom and motion audit with a ranked fix list. |
| [`ux-heuristic-review`](skills/ux-heuristic-review) | Task-based usability review with severity-ranked findings. |
| [`design-system-components`](skills/design-system-components) | Reusable components with variants, states, props, tokens and docs. |
| [`ui-performance`](skills/ui-performance) | Perceived speed, layout stability, lists, animation smoothness and measurement. |
| [`premium-minimal-ui`](skills/premium-minimal-ui) | Premium, calm, high-contrast look: soft light gradients, black pill buttons, one accent, one hero illustration. |
| [`motion-design`](skills/motion-design) | When to animate, timing, easing, choreography, performance and reduced motion. |
| [`micro-interactions`](skills/micro-interactions) | Button, toggle, confirmation, gesture and haptic details that make controls feel responsive. |
| [`scroll-and-entrance-animation`](skills/scroll-and-entrance-animation) | Scroll reveals, staggered entrances, hero sequences and parallax that stay smooth and accessible. |
| [`page-transitions`](skills/page-transitions) | Screen and route transitions, shared elements, sheets, View Transitions and native navigation motion. |
| [`svg-and-lottie-animation`](skills/svg-and-lottie-animation) | Inline SVG, CSS and Lottie animation: loaders, animated icons and illustrations, optimized and accessible. |
| [`recreate-motion-from-reference`](skills/recreate-motion-from-reference) | Rebuild an animation from a recording, gif or description by measuring it, then compare and iterate. |
| [`color-palette-recipes`](skills/color-palette-recipes) | Premium palettes with verified contrast, gradient rules and a fix-it table for kiddish, neon and default AI colors. |
| [`style-directions`](skills/style-directions) | Catalog of premium visual directions (soft fintech, dark bento, mono glass, sage commerce, blush, pastel wellness, spatial glass, aurora) and how to choose. |
| [`glass-and-depth-ui`](skills/glass-and-depth-ui) | Frosted glass, translucent layers, soft shadows and depth that stay readable, with fallbacks. |
| [`bento-layouts`](skills/bento-layouts) | Modular bento card grids with one hero card, spans, responsive reflow and consistent card styling. |
| [`navigation-bar-styles`](skills/navigation-bar-styles) | Ten bottom navigation styles (minimal, glass, floating, pill, center action, gradient, indicator, dock) with specs and accessibility. |
| [`hero-visuals-and-3d`](skills/hero-visuals-and-3d) | Focal visuals: 3D objects, product cutouts, isometric art, floating UI cards and device mockups. |

Start with `brief-from-messy-request` when the request is short or unclear, and `ui-screen-rules` for any screen. Skills refer to each other by name, so each one also works installed alone.

## Install

### Claude Code (plugin)
```
/plugin marketplace add notdevway/ios-ui-ux-antislop
/plugin install ios-ui-ux-antislop@ios-ui-ux-antislop
```
To try a local checkout: `/plugin marketplace add ./path/to/ios-ui-ux-antislop`.

### Codex, Gemini CLI, Cursor, GitHub Copilot (VS Code), and Claude Code without the plugin
The installer copies (or `--link`s) the canonical skills into the folder each tool reads:

```bash
git clone https://github.com/notdevway/ios-ui-ux-antislop && cd ios-ui-ux-antislop
bash scripts/install.sh --target agents  --scope project --project-dir /path/to/your/app   # Codex, Gemini CLI, Cursor
bash scripts/install.sh --target copilot --scope user                                       # GitHub Copilot in VS Code
bash scripts/install.sh --target claude  --scope user                                       # Claude Code, skills folder instead of the plugin
bash scripts/install.sh --target all --scope user --dry-run                                 # preview everything
```
It refuses to overwrite a skill that differs from this repository's copy (use `--force`), and `--uninstall` removes only unmodified copies of these skills. Do not install the plugin *and* copy into `~/.claude/skills`.

| `--target` | Reads (user / project) | Tools |
|---|---|---|
| `claude` | `~/.claude/skills` / `.claude/skills` | Claude Code |
| `agents` | `~/.agents/skills` / `.agents/skills` | OpenAI Codex, Gemini CLI, Cursor |
| `copilot` | `~/.copilot/skills` / `.github/skills` | GitHub Copilot in VS Code |

Tools change their skill folders over time. If a skill does not load, check that tool's current documentation.

### Claude apps (claude.ai, Desktop)
Ready-made `.skill` archives are in [`dist/`](dist) (built by `scripts/package_skills.py`). Add them where the app lets you manage skills.

### Tools with no skill support
Copy [`templates/CLAUDE.md`](templates/CLAUDE.md) into your app project (Claude Code loads `CLAUDE.md`; many other agents read `AGENTS.md` and accept the same text). It carries the ten rules into every session.

## The tools

| Tool | What it does |
|---|---|
| `node scripts/check_screen.mjs <url-or-file>` | Opens a page in real Chromium at desktop, tablet and phone sizes, light and dark, and measures horizontal overflow, tap targets, text and field sizes, contrast, long ungrouped lists and clipped text. `--click` opens panels first; `--reduced-motion` tests that mode. Needs Playwright. |
| `python3 scripts/squint_test.py <url>` | Screenshot, blur, report what still stands out; `--expect` selectors must rank in the top 15% by salience. Writes before, blurred and side-by-side images. |
| `python3 scripts/audit_swift.py <sources>` | Heuristic audit of Swift/SwiftUI for fake functionality (empty handlers, success after a timer, fake progress, money as `Double`, secrets in `UserDefaults`) and token violations. `--md` audits snippets in docs. |
| `python3 scripts/palette_audit.py <paths>` | Flags garish color: pure primaries, purple-to-pink and rainbow gradients (errors), too many hue families or vivid colors (warnings). `--strict` fails on warnings. |
| `python3 scripts/contrast_check.py <theme.json>` | WCAG contrast for every required color pair in light and dark. |
| `python3 scripts/validate_repo.py` | Frontmatter, manifests, references, rule sync, motion-token parity, stale `dist/`. |

`examples/dashboard/` is a working dashboard built from the `dashboard-design` rules (sample data, no dependencies). Serve it with `python3 -m http.server --directory examples/dashboard 8000`.

## What was verified (and what was not)

Run in a Linux sandbox with headless Chromium:

| Check | Result |
|---|---|
| `python3 scripts/validate_repo.py` | 0 errors, 0 warnings |
| `python3 scripts/contrast_check.py skills/ios-design-intelligence/themes/*.json` | all pairs pass, both themes, light and dark |
| `node --test tests/algorithms.test.mjs` | 6 of 6 |
| `python3 tests/dashboard.e2e.py` | 48 of 48 behavior tests in Chromium |
| `node scripts/check_screen.mjs` on the served example dashboard | 0 failing checks, 0 warnings |
| `bash tests/install.test.sh` | 18 of 18, in throwaway home and project directories |
| `bash tests/negative_controls.sh` | 10 of 10: the checkers fail on deliberately bad input |
| `bash tests/palette_audit.test.sh` | 12 of 12: garish palettes are flagged, refined ones pass |
| `python3 scripts/audit_swift.py --md skills/` | 0 findings |

**Not verified:**
- The Swift and Kotlin code has **not been compiled or run**. Treat code snippets as reviewed starting points.
- `claude plugin validate .` was not run (it needs the Claude Code CLI). Run it before publishing a new version.
- The skills were not tested inside each agent product. Installation was tested only as file placement.
- Safari, Firefox, real devices, screen readers and real-world performance profiling were not tested. The checker measures; it does not judge taste.

## Tension between the ten rules and dense dashboards

Rule 1 (44 px targets) and rule 2 (16 px body and field text) make some dashboards less dense than usual. The skills resolve this by making the *touchable box* 44 px while keeping icons small, getting density from grouping, strips and tight line height, and treating metadata (13 px minimum) separately from body text. If you prefer a pointer-only compact mode, change the rules in `skills/ui-screen-rules/SKILL.md`, then run `python3 scripts/sync_rules.py`.

## Contributing

Keep each skill focused and under about 500 lines in `SKILL.md` (details in `references/`). Explain why a rule exists. Don't copy text from other sources. Reference other skills by **name**, not path, so every skill works when installed alone. Run the checks above before opening a pull request.

## License

MIT, see [LICENSE](LICENSE). Independent project, not affiliated with or endorsed by Apple, Google or Anthropic. Product and platform names are trademarks of their owners, used descriptively.
