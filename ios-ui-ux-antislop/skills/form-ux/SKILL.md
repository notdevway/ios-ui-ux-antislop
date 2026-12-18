---
name: form-ux
description: Design and build forms that people finish without errors or frustration, including sign-up, sign-in, checkout, settings, search filters and multi-step forms on web, iOS and Android. Covers labels, input types, autofill, keyboards, validation timing, error messages, required fields, grouping, multi-step progress and submit behavior. Use this skill whenever a form, field, input, validation message or checkout is being created, changed or reviewed.
---

# Form UX

Every field is a cost. The best form asks for less, fills in what it can, and tells the person plainly what went wrong. Standing rules from `ui-screen-rules` apply (44px targets, 16px field text, spacing hierarchy, progress for steps).

## Ask for less

1. List the fields. For each, write who needs it and when. Remove or postpone the rest.
2. Do not ask what you can detect (country, locale, time zone, card type).
3. One column. Two columns only for short pairs like city and postcode or month and year.
4. Do not ask people to type the same thing twice. Offer a show-password toggle instead of a confirm field.

## Field anatomy

- A visible label above the field, always. A placeholder is an example, never a label (it disappears and fails contrast).
- Optional hint under the label for format or reason. Keep it short.
- Mark the minority: write "(optional)" when most fields are required, or mark required ones when most are optional.
- Field and text size at least 16px (prevents iOS zoom). Height at least 44px.
- Width hints length: a postcode field is not full width.

## Right input, right keyboard

| Data | Web | Native |
|---|---|---|
| Email | `type="email"`, `autocomplete="email"`, `inputmode="email"` | email keyboard, email content type |
| Phone | `type="tel"`, `autocomplete="tel"` | phone pad |
| One-time code | `inputmode="numeric"`, `autocomplete="one-time-code"` | one-time-code content type |
| Password | `type="password"`, `autocomplete="current-password"` or `new-password` | secure field, password content type |
| Amount, quantity | `inputmode="decimal"` or `numeric` | decimal or number pad |
| Name, address | proper `autocomplete` tokens (`given-name`, `street-address`, `postal-code`) | matching content types |
| Date | native date input or a picker with typed fallback | native date picker |

Never block paste in password or code fields. Do not auto-capitalize emails or usernames.

## Validation

- Validate when the person leaves a field (blur) or submits. Not on every keystroke, except for live help such as password strength or username availability.
- Once a field has shown an error, re-check it as they type so the error clears the moment it is fixed.
- On submit failure, keep everything they typed, move focus to the first error, and show a summary at the top if there are several.
- Error text sits next to its field, is linked with `aria-describedby`, uses color plus an icon or words, and says how to fix it (see `ui-copywriting`).
- Prefer prevention: input masks that do not fight the person, steppers, pickers, sensible limits.
- Accept messy input and clean it (spaces in phone numbers and card numbers, upper or lower case). Reject only what cannot be understood.

## Buttons and submit

- One primary action, named by outcome ("Create account", "Pay 24.00").
- Show loading immediately on submit, disable repeat taps, keep the label readable.
- Do not disable the submit button before the form is complete unless you also explain what is missing. Prefer enabling it and showing errors on press.
- Confirm success only after the server confirms. Never show success for an action that has not happened.
- Destructive or irreversible submits need a clear label and a confirmation or undo.

## Long and multi-step forms

- Group related fields under one heading (`fieldset` and `legend` on web).
- Split into steps only when the form is long or branching. Show "Step 2 of 4" from the first step, allow back without losing data, and save progress.
- Put the hardest or most personal questions late, after commitment, unless they decide eligibility.
- Review screen before a final irreversible submit.

## Special cases

- **Sign in:** allow email or username, offer password manager support, show a clear forgot-password path, and use the same error for wrong user and wrong password to avoid account leaks.
- **Sign up:** social or passkey options first if the product supports them. Explain password rules before the person fails them.
- **Checkout:** guest option, address autofill, show total and fees before the last step, accessible payment fields, no surprise costs at the end.
- **Search and filters:** apply filters live when results are fast, otherwise offer an Apply button. Show active filters and a clear-all control.
- **Settings:** save each change at once with confirmation, or use one explicit Save. Do not mix both in one screen.

## Check before finishing

1. Complete the form with only the keyboard (web) or with the on-screen keyboard (native).
2. Trigger every error on purpose. Is each message specific and next to its field?
3. Try a slow network and a double tap on submit.
4. Run it at 320px width and at 200% zoom.
