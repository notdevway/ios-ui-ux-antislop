# Pre-ship UI checklist (iPhone)

**Structure**
- [ ] The screen has one clear job and one primary action.
- [ ] Navigation pattern fits (tab bar / push / sheet / full-screen); back and dismiss work as expected.
- [ ] Edge-swipe back is not blocked.

**Layout**
- [ ] Content stays inside safe areas; backgrounds extend under them.
- [ ] Looks right on the smallest and largest current iPhone, portrait. (Landscape and iPad if supported.)
- [ ] Keyboard never hides the focused field or the submit button.
- [ ] Spacing uses one scale; related things are grouped.

**Text and color**
- [ ] System text styles, so Dynamic Type works; tested at the largest accessibility size without clipping.
- [ ] Dark mode checked; semantic colors; contrast ok.
- [ ] Meaning is never color-only.

**Controls**
- [ ] Touch targets 44 x 44 pt or more.
- [ ] Button labels are specific verbs; destructive actions are marked and confirmed.
- [ ] Forms use correct keyboard types, autofill content types and return keys.

**States**
- [ ] Loading, empty, error, offline, and "lots of data" all designed.
- [ ] Empty states explain and offer the next action.
- [ ] Errors say what to do next and allow retry.

**Accessibility**
- [ ] VoiceOver labels/hints on icon-only and custom controls; sensible reading order.
- [ ] Reduce Motion respected; no information only in animation.
- [ ] Works with Bold Text and Increase Contrast.

**Polish**
- [ ] Haptics only where meaningful.
- [ ] Permission prompts are asked in context with a clear reason string.
- [ ] No placeholder text, lorem ipsum or dead buttons.
