---
name: navigation-and-ia
description: Plan information architecture and navigation for apps and websites, including what the top-level destinations are, how screens are grouped and named, which navigation pattern fits (tab bar, sidebar, top navigation, drawer, hub), breadcrumbs, deep links and back behavior. Use this skill whenever a new product or section is structured, when navigation feels confusing or crowded, when adding a screen and deciding where it lives, or when converting a site map into screens.
---

# Navigation and information architecture

People should always know where they are, what is nearby and how to get back. Decide the structure on paper before drawing screens. Standing rules in `ui-screen-rules` apply (especially rule 5 on long menus and rule 8 on ordering).

## Build the structure

1. **List the tasks**, not the features. What does a person come here to do, most often first?
2. **Group** tasks that share an object or a goal. Name each group with the word users would say.
3. **Pick top-level destinations**: the groups used daily. Everything else lives one level down or in a menu.
4. **Draw the paths** for the three most common tasks. If any needs more than three taps or clicks from the home screen, restructure.
5. **Name consistently.** One word per concept, the same in navigation, headings and buttons.

## Pick the pattern

| Pattern | Best for | Limits |
|---|---|---|
| Bottom tab bar | Phones, 3-5 peer destinations used often | Never more than 5. Do not use for actions or for rarely used items |
| Sidebar | Desktop and tablet apps with 5-12 destinations, collapsible groups | Collapse to a drawer or rail on small widths |
| Top navigation | Websites with 3-7 sections | Move extras into a "More" menu, keep the primary action as a button |
| Hub and spoke | Task launchers, settings, dashboards | Every spoke needs a clear way back to the hub |
| Stack (drill down) | Lists to detail to edit | Keep depth shallow, back always works |
| Search first | Large catalogs, documents, inboxes | Pair with browse for people who do not know what to type |
| Wizard | One linear task with steps | Show progress, allow back (see `form-ux`) |

## Orientation

- The current location is always visible: selected tab, highlighted nav item, page title, breadcrumbs on deep hierarchies (three levels or more).
- Titles on a screen match the label of the link that led there.
- Back goes to the previous screen, restores scroll position and filters, and never loses typed input without warning.
- Do not hide primary navigation behind a menu icon on desktop widths.
- Unavailable destinations are shown disabled with a reason, or hidden when irrelevant to the role.

## Labels

- Use nouns for places ("Orders", "Settings") and verbs for actions ("Add item").
- Avoid clever names, internal jargon and icon-only navigation (labels beat icons for comprehension).
- Keep labels short enough to fit translated (see `i18n-and-rtl-ui`).
- Put the most used item first and the account or settings item last (rule 8).

## Hierarchy depth and breadth

- Prefer a wide, shallow structure (7 plus or minus a few items per level, grouped) over a deep one.
- If a level has more than about seven items, group them with headings, search or progressive disclosure.
- A page should have one clear parent. Avoid the same screen reachable only by unrelated, unexplained paths.

## Deep links and state

- Every meaningful screen has an address: a URL on the web, a link or route in the app. Sharing and reopening land on the same content.
- Handle links to content that no longer exists or needs sign-in with a clear message and a route to sign in or to the nearest valid place.
- Restore the last state after the app is killed when it saves effort (draft, scroll, selected tab).

## Responsive changes

| Width | Navigation |
|---|---|
| Compact (phone) | Bottom tabs or a top bar with menu |
| Medium (tablet portrait) | Rail or collapsible sidebar |
| Expanded (desktop, tablet landscape) | Full sidebar or top navigation, list-detail panes |

## Check

- A new person can say where they are and name two other places they could go, on every screen.
- The three most common tasks take three steps or fewer.
- Every destination is reachable by keyboard and screen reader in a sensible order.
