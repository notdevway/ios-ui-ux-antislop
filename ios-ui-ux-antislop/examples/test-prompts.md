# Test prompts

Use these to check a skill is being picked up and giving useful results.

**ios-ui-build**
1. "Build a Settings screen in SwiftUI for a plant-care app: profile, reminder time, notifications toggle, sign out."
2. "My React Native login screen looks like a website. Make it feel native on iPhone."
3. "Make a list screen with search, pull to refresh, and proper empty and error states."

**ios-ui-review**
1. (attach a screenshot) "Review this checkout screen and tell me what to fix first."
2. "Here's my SwiftUI onboarding code. What breaks at large text sizes or in dark mode?"
3. "Is this ready to submit to the App Store from a UI point of view?"

**ios-flows**
1. "Plan onboarding for a habit tracker: 3 screens, notification permission, optional sign-up."
2. "Design a paywall flow with a 7-day trial and what App Review will check."
3. "Add account deletion to my app. What screens and copy do I need?"

**What to look for:** the right skill triggers, the answer covers states and edge cases, and the output says what was not verified.

**ios-design-intelligence**
1. "Design a premium, vintage-modern home screen for a recipe app. Give me the tokens first, then SwiftUI."
2. "Make my onboarding headline animate in, but keep it accessible and respect Reduce Motion."
3. "Build a login screen that handles wrong password, offline, and rate limiting. Don't fake success."
4. "Build the checkout screen and payment flow. What happens if the network drops right after I tap Pay?"
5. "My app looks AI-generated. Review it and fix what you find." (attach code or screenshots)

**What to look for:** a token set before screens; each button wired to a real action; five distinct payment statuses; success only after server confirmation; Reduce Motion handled; honest note on what was not verified.

**dashboard-design**
1. "Build an analytics dashboard for a small online shop. Compact, not a template."
2. "My admin dashboard has huge cards, giant headings and wastes half the screen. Fix it." (attach code or screenshots)
3. "Make this dashboard work on phone and tablet without horizontal scroll, and animate it without slowing it down."
4. "Design a finance dashboard for a personal budgeting app on iPhone."

**ui-screen-rules**
1. "Add a settings screen to my app." (check the answer against all ten rules and says which were measured)
2. "Check this screen against Jakob's, Hick's, 60-30-10, Von Restorff, aesthetic-usability, peak-end and Zeigarnik, and fix what breaks them." (attach the screen)

**What to look for (dashboards):** a stated structure choice that isn't the default template; one container for related KPIs instead of four cards; 16px body and 44px targets; real filters, tabs and export; reduced-motion handled; the checker was actually run and its output reported.
