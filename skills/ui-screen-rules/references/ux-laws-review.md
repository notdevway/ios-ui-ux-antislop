# Seven UX laws: review lens

Use this when asked to check a screen against these laws. For each law: say **what you changed**, or **why it already passes** with evidence, and show before and after (screenshots or code diff). Don't mark a law as passing without looking.

| Law | Passes when | How to test | Common fixes |
|---|---|---|---|
| **1. Jakob's Law** | It works the way people's other apps do. | Compare navigation, icons, gestures and control behavior with the platform's standard patterns and with 2 or 3 well-known apps of the same kind. | standard tab bar/back behavior, system controls, familiar icons with labels, conventional placement of search, settings and profile |
| **2. Hick's Law** | One clear thing to do, not a wall of choices. | Count the visible actions and choices on first view. Is there one primary action? Are choices over about seven grouped? | one primary button, move rare actions into a menu, progressive disclosure, sensible default selected |
| **3. 60-30-10** | The main (neutral/background) color covers about 60%, a second color about 30%, the accent about 10%. | Estimate area per color from a screenshot (a quick pixel histogram works), then adjust. | reduce accent area, make surfaces and text the 60/30, keep the accent for action and selection |
| **4. Von Restorff** | The main button is the only thing in the accent color. | List every element using the accent. Anything that isn't the primary action needs a different treatment. | selected state via weight, underline or neutral fill, not accent; links via underline; charts in neutral tones with one emphasized series |
| **5. Aesthetic-usability** | It looks finished: aligned, evenly spaced, consistent. | Overlay a grid; check shared left edges, the spacing scale, a single radius/shadow/border system, consistent icon style, no clipped or orphaned text. | spacing tokens, shared alignment, consistent components, remove one-off styles |
| **6. Peak-end** | Finishing the main task feels good (a satisfying, honest completion moment). | Complete the main task. What is the last thing seen? Is it clear, rewarding and short? | a confirmation with a meaningful summary, a restrained animation (`animation-system.md` in `ios-design-intelligence`), haptic on iOS. Only after the task really succeeded, never as a fake celebration |
| **7. Zeigarnik** | Progress is shown, so people want to finish. | Look at every multi-step or incomplete thing (setup, profile, upload). Is progress visible and the next step obvious? | step indicator ("2 of 4"), checklist with completed items, saved partial progress, a resume prompt |

## Tensions with other rules (resolve them out loud)

- **Law 4 vs charts and navigation:** "accent only on the main button" is strict. Dashboards often need an accent for the current navigation item or a highlighted data series. Either use neutral emphasis for those (preferred under this law) or tell the user you kept the accent there and why.
- **Law 3 vs dark mode:** the 60-30-10 split still applies; the 60 becomes the dark background.
- **Law 6 vs honesty:** peak-end never justifies showing success early. See `ios-design-intelligence` (processing states, checkout).
- **Law 2 vs the ten rules:** rule 5 (about seven items) and Hick's law agree; when in doubt, reduce.

## Reporting format

For each law: **Verdict** (pass / fixed / partly), **Evidence** (what you measured or saw), **Change** (before then after), **Residual risk** (what you didn't verify).
