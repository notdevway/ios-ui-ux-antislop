---
name: ios-flows
description: Plan or fix multi-step iPhone app flows before building them, including onboarding, sign-up and sign-in, permission prompts, paywalls and free trials, subscription management and cancellation, account deletion, settings, search and checkout. Use this skill whenever the user designs or rebuilds a flow in an iOS or mobile app, asks how apps usually handle onboarding, paywalls or permissions, worries about App Store review for login, subscriptions or account deletion, or asks for a flow in a vibe-coded app.
---

# iPhone app flows

A flow is a chain of screens with a goal. Design the chain first (goal, steps, exits, failure paths), then the screens (use `ios-ui-build`). For the behavior and states of login and checkout screens, use `ios-design-intelligence` (authentication and checkout references); this skill covers the flow and policy level.

Standing rules from `ui-screen-rules` apply to every screen in a flow; rule 10 in particular means any multi-step flow shows how close the person is to done.

## How to work

1. **Goal and success metric** in one line ("new user logs first watering within 2 minutes").
2. **Shortest path**: list the minimum steps. Remove or defer anything not needed to reach the goal.
3. **Map the unhappy paths**: denied permission, no network, wrong password, cancelled purchase, back button mid-flow, app killed mid-flow, returning user.
4. **Write the screen list** (name, purpose, primary action, exits) before any UI.
5. **Check the store-policy notes** below, and tell the user to verify the current App Review Guidelines because they change.

## Onboarding
- Show value fast. 2 to 4 screens max, skippable, never a wall of permission prompts. Let people try the product before signing up if possible.
- Teach by doing (a first-use empty state with a clear action) rather than by carousel.
- Ask for personalization only if it changes what they see right now. Remember progress if interrupted.

## Sign-up and sign-in
- Offer the fewest fields. Autofill-friendly fields (`textContentType`), password manager support, passkeys where you can.
- If the app offers third-party or social sign-in, App Review expects a privacy-preserving equivalent such as **Sign in with Apple** (see guideline 4.8 and check its current wording).
- Clear error copy ("That password doesn't match. Reset it?"). Don't reveal whether an email exists if that is a security concern.
- Provide sign-out and a route back from every auth screen.

## Permissions (camera, location, notifications, photos, contacts, tracking, etc.)
- Ask **in context**, right when the feature is needed, not at launch.
- A short pre-prompt screen can explain the value, but only show it when the system prompt is one-shot (notifications, tracking); give the user a real "Not now".
- The system alert text comes from your Info.plist purpose string: write it specifically ("Used to scan plant tags").
- Handle **denied**: explain what's lost and offer a button that opens the app's Settings page. Never loop the prompt.
- Request the least access that works (e.g., while-using location, limited photo access).
- Tracking across apps requires App Tracking Transparency; don't invent your own look-alike prompt.

## Paywalls, trials and subscriptions
- Show what the user gets, the **price and billing period clearly**, trial length and when billing starts, and how to cancel.
- Offer a visible close button and a path to keep using the free tier if one exists.
- Include **Restore Purchases**, links to terms and privacy, and use StoreKit for digital goods/subscriptions.
- Time the paywall after the user has felt value, not before.
- Provide a way to **manage or cancel** the subscription (link to the system subscription management screen) and make it findable in Settings.
- Never use fake urgency or hide the close button. Check current App Review guidelines on subscriptions (section 3.1) for disclosure requirements.

## Account deletion
- If your app lets people create an account, apps are expected to let them **start account deletion inside the app** (guideline 5.1.1(v)). Put it in Settings > Account, explain what happens to data, confirm, and show confirmation.
- Deleting must not require a phone call or email only. Handle active subscriptions by telling the user how to cancel them.

## Settings
- Group by theme, use standard rows (toggles, pickers, navigation), put account and sign-out at a predictable place, link Privacy, Terms, Support, Version.
- Don't bury destructive options; separate them and confirm.

## Search
- Use the system search field pattern; show recents or suggestions on focus; clear empty state ("No results for ‘x’. Try fewer words.").
- Filters should be visible when active and easy to clear.

## Checkout
- Offer Apple Pay where you take physical goods or services (digital goods use in-app purchase), guest checkout if possible, show total with taxes and shipping before the last step, save progress, and give a clear confirmation with next steps.

## Output format

Give: **goal**, **flow diagram as a short numbered list or arrows**, **screen table** (screen, purpose, primary action, edge cases), **risks and policy notes**, and **open questions** only if they change the design. Then offer to build the screens.
