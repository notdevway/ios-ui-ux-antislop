---
name: settings-and-profile-ux
description: Design settings screens, account and profile pages, preferences, privacy controls, security options and destructive actions like sign out, data export and account deletion for apps and websites. Covers grouping, naming, defaults, saving behavior, search within settings, confirmations and clear explanations. Use this skill whenever a settings page, preferences panel, account page or profile editor is created or reorganized, or when settings feel like a dumping ground.
---

# Settings and profile UX

Settings are where design decisions that were never made end up. Fewer, better defaults beat many toggles. Layout rules from `ui-screen-rules` apply, especially rule 7 (related settings together) and rule 9 (smart defaults).

## Before adding a setting

1. Can the product choose well automatically? Then do that.
2. Will many people actually change it? If few, hide it under an advanced area.
3. Can the choice be made at the moment it matters instead of in a faraway screen?
4. Does it have a safe default and an obvious name?

## Structure

- Group by what people want to do, not by internal modules: Account, Notifications, Privacy and security, Appearance, Language and region, Data, Help and about.
- Most used and most important first. Account identity at the top, destructive and sign-out last (rule 8).
- Keep a flat list of groups with section headings. Use detail screens for groups with more than a handful of items.
- Add search in settings once there are more than about twenty items.
- Each row: a clear label, a current value or toggle state visible without opening, and a short description when the effect is not obvious.

## Controls

| Choice | Control |
|---|---|
| On or off, applies immediately | Switch |
| One of a few options | Segmented control, radio list or a row that opens a picker |
| One of many | Select or picker screen with search |
| Free text | Field with validation (see `form-ux`) |
| Action | Button or navigation row with a verb |
| Link to another area | Row with a chevron and the destination name |

- Switch labels describe the "on" state ("Email me weekly summaries"). Avoid negatives ("Disable no-reply mode").
- Do not mix auto-save and Save button on one screen. Prefer instant save with brief confirmation. Use an explicit Save for multi-field forms such as the profile editor, and warn about unsaved changes.
- Reflect system settings (appearance, language, notifications) and link to them instead of duplicating.

## Profile and account

- Show who is signed in (name, email, avatar) at the top, with edit access.
- Editing identity: validate in place, show uniqueness checks early, require re-authentication for sensitive changes (email, password, payment, security).
- Show security status (verified email, two-factor, active sessions and devices) with simple actions to fix problems and sign out other devices.
- Linked accounts and connected apps: show what each can access and an obvious way to disconnect.

## Privacy and data

- Plain-language explanation of what is collected and why, with controls for each optional use (analytics, personalization, marketing).
- Provide data export and account deletion within the product, not only through support.
- Deletion: explain what is deleted and what is kept, any waiting period and how to cancel, ask for the account password or a confirmation word, and send a confirmation. Do not use dark patterns to hinder it.
- Subscriptions: show plan, renewal date, price and a direct cancel path (see `ios-flows` for store rules).

## Destructive and sensitive actions

- Separate visually and place away from frequent actions. Use a danger color with a text label, not color alone.
- Confirm with specific wording ("Delete account and 214 files"). Offer undo where possible.
- Sign out is easy to find and safe. Confirm only if unsaved work would be lost.

## Help and about

- App version, terms, privacy policy, licenses, contact and feedback, and a status page if relevant. Keep them at the bottom.
- Provide a way to copy diagnostic information for support, with sensitive data excluded.

## Check

1. Can someone find any setting in two taps or one search?
2. Does every toggle show its state and take effect as described?
3. Are all labels free of jargon and double negatives?
4. Does the screen work with large text, dark mode and a screen reader?
