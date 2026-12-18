---
name: ui-copywriting
description: Write interface text that is clear, short and human, including button labels, headings, error messages, empty states, confirmations, permission prompts, onboarding text, tooltips and notifications. Use this skill whenever any text appears in an interface you build or review, when the person asks for microcopy or better wording, when error messages say something generic like an error occurred, or when placeholder text such as lorem ipsum would otherwise be left in.
---

# UI copywriting

Interface text is part of the design. Say what the person needs to know, in the fewest plain words, in the order they need it.

## Principles

1. **Say what it does.** Buttons are verbs naming the result: "Save changes", "Send invite", "Delete project". Not "OK", "Submit", "Yes".
2. **Plain words.** Write for a tired person on a phone. Short sentences, common words, no jargon, no filler ("Please note that", "In order to").
3. **Front-load.** Put the important word first: "Password must be 8+ characters", not "You will need to make sure that your password..."
4. **Be specific.** "Couldn't reach the server. Check your connection and try again." beats "Something went wrong."
5. **Sentence case** for buttons, headings and labels. Reserve capitals for names.
6. **One voice.** Friendly and direct. No jokes in errors, no blame, no exclamation marks except real celebration.
7. **Consistent terms.** One name per thing across the product (do not alternate "workspace", "project" and "space").
8. **Real content only.** Never ship lorem ipsum, fake names that look real, or invented numbers presented as data.

## Patterns

| Situation | Formula | Example |
|---|---|---|
| Primary button | Verb + object | Add to cart |
| Destructive confirm | Say what is lost, name the button after the action | "Delete 12 photos? This can't be undone." Buttons: Cancel, Delete photos |
| Error | What happened, why if known, how to fix | "Card declined. Check the number or try another card." |
| Field error | Fix instruction only | "Enter a date after today" |
| Empty state | What lives here, why it is empty, the first action | "No invoices yet. Create your first invoice to track payments." + button |
| Success | Confirm the result, say what happens next | "Invite sent to maria@example.com. She will see it within a minute." |
| Loading | Say what is happening if it takes over a few seconds | "Uploading 3 of 8 photos" |
| Permission prompt | Why, benefit, before the system dialog | "Allow notifications so we can tell you when your order ships." |
| Offline | Say it, say what still works | "You're offline. Changes will sync when you reconnect." |
| Tooltip | Extra detail, never essential information | Under 10 words |

## Rules by element

- **Headings:** describe the content, not the feature name. Under 8 words.
- **Labels:** nouns, short ("Email", "Delivery date").
- **Links:** make sense out of context. "View pricing", not "Click here".
- **Placeholders:** example values only ("name@example.com"), never instructions.
- **Numbers and dates:** localized, with units ("3 items", "2 days ago", "Jan 5, 14:30"). Use proper pluralization.
- **Truncation:** keep the meaningful end of long text (file extensions, ids) and make the full text available.
- **Emoji and symbols:** sparing, never the only carrier of meaning.

## Error message checklist

- Does it say what happened, in human words, with no codes or stack traces?
- Does it tell the person what to do next?
- Does it avoid blame ("You entered an invalid email") in favor of help ("Enter an email like name@example.com")?
- Is the retry or help action right there?

## Length and translation

- Leave room: translated text is often 30-50% longer. Never fix button widths to the English text.
- Keep strings whole. Do not build sentences by joining fragments, because word order differs between languages.
- Avoid idioms and puns. Keep strings in a resource file when the project has one.

## Tone by moment

Calm and short for errors and money. Warmer for onboarding and success. Neutral and exact for legal, privacy and destructive actions. Never cute when the person is stuck or has lost something.
