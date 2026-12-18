# Visual language: vintage-modern

**Idea:** the structure and restraint of good print (clear hierarchy from type, hairline rules, warm paper tones, tabular numerals) combined with modern, precise interaction. It should feel timeless, not nostalgic costume. It is an original direction; do not recreate Apple's apps or any brand's exact look.

## Typography

- **At most two families:** a serif for display and key numbers, a sans for controls and dense text. Zero-dependency option: system serif (`.system(.largeTitle, design: .serif)`) + system sans.
- Openly licensed display options (bundle and register under `UIAppFonts`; **check each font's license file at its source before shipping**): Fraunces, Newsreader, Instrument Serif. Pair with the system sans or Inter.
- Custom fonts must still scale: `Font.custom("Newsreader", size: 34, relativeTo: .largeTitle)`.
- A small scale, not ad-hoc sizes. Map each role to a text style so Dynamic Type works:

| Role | Style | Face | Notes |
|---|---|---|---|
| Display | largeTitle | serif, semibold | one per screen, slight negative tracking |
| Title | title2 | serif | section heads |
| Headline | headline | sans, semibold | row titles, button labels |
| Body | body | sans | default reading text |
| Caption | footnote / caption | sans | secondary info, never below caption size |

- Numbers: `.monospacedDigit()` for prices, timers, counters so columns don't jitter.
- Typographic details: real apostrophes and quotes (’ “ ”), en/em dashes, proper ellipsis, no ALL CAPS paragraphs. An uppercase/small-caps "eyebrow" label is allowed only when it carries information (category, section), never as decoration.
- Line length for reading text about 45 to 75 characters; use generous leading on serif body.

## Space, grid and shape

- **4 pt base unit.** Spacing scale: 4, 8, 12, 16, 24, 32, 48. Horizontal screen margin 20. Pick vertical rhythm (multiples of 8) and keep it.
- **Radii:** two sizes plus capsule. Example: 10 for controls and inputs, 20 for cards and sheets, capsule for pills. For nested shapes use concentric radii (inner = outer minus the padding between them). Avoid large radii everywhere.
- **Rules over boxes:** separate content with hairlines and space before reaching for cards. Hairline thickness: `1 / displayScale` (read `@Environment(\.displayScale)`).
- Alignment is a feature: share left edges, align baselines of mixed text sizes (`firstTextBaseline`), optically align icons with adjacent text.
- Use asymmetry and scale contrast (a big serif number beside small labels) for personality, instead of decoration.

## Hierarchy (the squint test)

Blur your eyes. You should still see: 1) one focal point, 2) the primary action, 3) the grouping. Create emphasis with size, weight, color and space, in that order of preference, and use no more than three levels per screen. If two things compete, demote one.

## What "premium" means here

- Restraint: fewer elements, each with a reason.
- Consistency: every value from the token set.
- Detail: tabular numbers, aligned baselines, proper punctuation, real copy (never lorem ipsum), considered empty and error states.
- Responsiveness: immediate press feedback, no jank, tasteful haptics.
- Material honesty: surfaces step up in lightness/elevation with purpose (see `depth-3d.md`), no decoration masquerading as depth.

## Signature moves (pick one or two per app, not all)

- Ledger rules and tabular serif numerals for money, stats and schedules.
- Large editorial headline with small supporting text, left-aligned, ragged right.
- A single accent used only for the primary action and the current selection.
- Tonal paper surfaces (flat color steps) instead of images or textures; no asset dependencies.

## Don'ts

Generic card-grid dashboards, purple-blue gradient heroes, glow, floating blobs, three different radii per screen, mixed icon families, centered everything, labels that repeat what the control already says. See `anti-ai-slop.md`.
