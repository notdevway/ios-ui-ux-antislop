---
name: notifications-and-feedback
description: Design in-app messages and system notifications that inform without annoying, including toasts, snackbars, banners, alerts, badges, push notifications, email nudges, permission timing and notification settings. Use this skill whenever a product tells the person something outside their current task, when choosing between a toast, banner, modal or inline message, when designing push or email notifications, or when notification volume or permission prompts feel intrusive.
---

# Notifications and feedback

Interrupt only for something the person needs or wants, at the lowest level of interruption that works. Wording belongs to `ui-copywriting`; status and error states belong to `ui-states`.

## Choose the channel

| Need | Use | Notes |
|---|---|---|
| Confirm a small action succeeded | Inline change or brief toast | Auto-dismiss in 4-6 seconds, offer undo for reversible actions |
| Explain a problem with a field or section | Inline message next to it | Persistent until fixed |
| Warn about a page-level condition | Banner at the top of the relevant area | Dismissible only if safe to ignore |
| Require a decision before continuing | Dialog | Rare. Clear question, specific button labels |
| Show background work or progress | Progress indicator in place, or a persistent task panel | Offer cancel when possible |
| Tell about something while the app is closed | Push notification | Only for time-sensitive or high-value events |
| Summarize non-urgent activity | In-app inbox, digest email | Batch instead of many single messages |
| Show unread or pending count | Badge | Clears when the person has seen the items |

## Toasts and snackbars

- Never the only place for an error or for important information. Anything the person must act on stays visible.
- Keep to one or two lines, one optional action, no stacking walls of messages.
- Do not auto-dismiss while hovered or focused, or when it holds an action. Announce via a polite status region for screen readers.
- Do not cover primary controls. Place consistently (bottom on phones, top or bottom corner on desktop).

## Dialogs and alerts

- Use for irreversible or costly decisions, not for information. Title states the question. Buttons are verbs naming the result, the safe one is the default, the destructive one looks different.
- Do not stack dialogs or show them on launch.

## Push notifications

- Ask for permission at a moment of value, after the person understands the benefit (for example after they follow something or place an order). Use a short pre-prompt explaining why. Do not ask on first launch.
- Content: who or what, what happened, what to do. Specific, short, front-loaded. No fake urgency, no marketing disguised as an alert.
- Respect time zones and quiet hours. Group related items. Replace outdated notifications instead of piling up.
- Deep link to the exact content. Opening it clears the matching badge and notification.
- Provide categories with separate controls, and a path in settings to change them. Honor system-level changes without nagging.
- Frequency: start low. If the person ignores a type, back off.

## Email and other channels

- Transactional messages (receipts, security) are always allowed and kept separate from marketing.
- Every marketing or digest message has a clear unsubscribe and a link to preferences. Do not make people log in to leave.
- Do not send a message that repeats what the app already showed seconds ago.

## Badges and counts

- Count only items that need attention. Cap large counts (99+). Never use a badge for promotion.
- Make a zero state calm: no badge at all.

## Settings

- Group by topic and channel, with plain names. Show what each setting does with one example.
- Provide "pause all" or snooze. Show the current state at a glance.
- Defaults: essential on, optional off or digest.

## Security and trust

- Do not put sensitive data (codes, balances, private messages) in lock-screen previews by default. Respect the device privacy setting.
- Verify requested actions inside the app. Never ask for passwords through a notification.

## Check

1. Can every notification be explained by "the person needs or wants this now"?
2. Can the person turn it off in two taps?
3. Does it work with VoiceOver, TalkBack and reduced motion?
4. Does it still make sense hours later, when it is read late?
