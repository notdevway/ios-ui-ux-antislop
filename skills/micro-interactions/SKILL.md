---
name: micro-interactions
description: Design and build small interaction details that make an interface feel responsive and alive, including button press states, toggles, checkboxes, success and error confirmations, pull to refresh, swipe actions, drag and drop, loading buttons, haptics and number changes. Use this skill whenever a control feels flat or unresponsive, when adding polish to buttons, forms or lists, or when designing feedback for actions on web, iOS or Android.
---

# Micro-interactions

A micro-interaction has four parts: a trigger, a rule, feedback and a loop or end state. Great ones are barely noticed, and their absence is felt. Timing and easing come from `motion-design`; copy from `ui-copywriting`.

## Feedback timing

- Acknowledge every tap within 100ms: a pressed state, a ripple, a highlight.
- If the result takes longer than 400ms, show progress right away (standing rule 4).
- Confirm completion visibly, then get out of the way.

## Controls

| Control | Interaction details |
|---|---|
| Button | Pressed state (scale to about 0.97 or darker fill), focus ring, disabled style, loading state that keeps the width and replaces the label with a spinner or progress, success state that returns to normal after a moment |
| Toggle | Thumb slides with a short ease-out, track color changes, the state is clear without color alone, tap area is 44px |
| Checkbox / radio | Check draws or scales in quickly, label is part of the tap target |
| Text field | Label stays visible, focus ring and border change, error shake or message appears next to the field, clear button when text exists |
| Stepper / counter | Number animates in the direction of change, long press repeats |
| Segmented / tabs | Selection indicator slides to the new option |
| Card / row | Pressed highlight, optional lift on hover for pointer devices only |
| Menu / popover | Grows from its trigger, closes on outside tap and Escape |

## Confirmations

- Success: a short check animation (under 500ms) plus a text change ("Saved"). Do not play it for trivial actions.
- Error: highlight the field or item, show the message nearby, move focus to the first problem. A brief horizontal shake (about 300ms) is acceptable for wrong input, off for reduced motion.
- Undo beats confirmation dialogs for reversible actions: show a snackbar or toast with Undo for several seconds.

## Gestures

- Every gesture has a visible alternative (a button or menu).
- Swipe actions reveal labeled, colored buttons; full swipe triggers the primary action with a confirm for destructive ones.
- Pull to refresh: the indicator follows the finger, snaps at the threshold, and the list shows updated content with a short "Updated" cue.
- Drag and drop: lift the item (shadow and slight scale), show valid drop targets, animate it into place, and support keyboard reordering.
- Long press: show feedback at about 300-500ms and provide an alternative path.

## Haptics and sound

- Haptics for meaningful moments only: selection changes, success, warnings, and confirmed destructive actions. Use the lightest type that works.
- Never rely on haptics or sound alone. Provide a visual equivalent. Sound is off by default and respects the system mute setting.

## Numbers and data changes

- When a value changes (balance, count), animate the digits or cross-fade with tabular figures. Keep it under 600ms. Briefly highlight the changed value.
- Lists that update live insert or remove items with a short height and fade animation so people do not lose their place.

## Rules of thumb

- One micro-interaction per action. Do not stack effects.
- Keep consistent shapes, timing and distances across the product.
- Everything remains usable with reduced motion: state changes are shown through color, icon or text rather than movement.
- Build and test on real touch devices. Hover-only effects do not exist on touch.
- Measure that animations never delay the next action.
