---
name: ui-states
description: Design and implement every state of an interface, not just the happy path, including loading, skeleton, empty, error, offline, partial, no results, disabled, success and permission denied states on web, iOS and Android. Use this skill whenever a screen fetches data, submits something, lists items, depends on permissions or the network, or when a generated screen only looks right with perfect sample data.
---

# UI states

A screen is finished when every state it can be in is designed and reachable. Most generated UI only shows the full-of-data state. List the states first, then build them.

## State checklist for any data view

| State | When | What to show |
|---|---|---|
| Initial loading | First fetch | Skeleton shaped like the final content (not a lone spinner over a blank page) |
| Refreshing | Data present, updating | Keep old content visible, add a small progress cue |
| Loaded | Data present | The designed view |
| Empty (first use) | Nothing created yet | What goes here, why empty, one primary action |
| No results | Search or filter returned nothing | Echo the query, suggest widening it, offer clear filters |
| Partial | Some parts failed | Show what loaded, mark the failed part with its own retry |
| Error | Request failed | Plain message, retry button, keep any typed input |
| Offline | No connection | Say so, show cached content if any, queue actions |
| Permission denied | Camera, location, notifications refused | Explain the benefit and offer a path to settings |
| Forbidden / not found | Missing or no access | Say which, give a way back |
| Too much | Thousands of items | Paginate or virtualize, never render everything |
| Slow | Over a few seconds | Show what is happening, offer cancel when possible |

## Loading

- Feedback appears at once for anything over 400ms (standing rule 4). Do not delay the indicator.
- Skeletons match the real layout and do not shift when content arrives.
- Determinate progress (percent, step count) when you know it, indeterminate otherwise.
- Do not block the whole screen for a small action. Disable the control and show state on it.
- Avoid flashes: if content arrives in under about 200ms, skip the skeleton.

## Empty states

- Explain, then act: a sentence saying what appears here, plus the button that creates the first item.
- Distinguish "nothing yet" from "nothing matches" from "you have no access".
- A simple illustration is optional. The text and the button are not.

## Errors

- Say what failed in plain words and what the person can do. Retry in place, without losing context.
- Distinguish recoverable (network, timeout) from not recoverable (deleted, no access), and offer a different next step for each.
- Validation errors live at the field. System errors live near the content or as a banner. Never use only a toast for an error the person must act on.
- Log the technical detail, do not show it by default.

## Optimistic updates and success

- Optimistic UI is fine for low-risk actions that nearly always succeed. Roll back with a clear message on failure.
- For payments, deletions, sends and anything irreversible, show success only after confirmation.
- Offer undo for destructive actions when you can, instead of a confirm dialog every time.

## Disabled and unavailable

- A disabled control says why nearby, or is replaced by an explanation. Do not leave the person guessing.
- Do not hide features that are unavailable. Show them with the reason, unless hiding is clearly safer.

## Implementation notes

- Model state explicitly (a status value: idle, loading, success, empty, error) instead of many booleans that can contradict each other.
- Build each state as its own previewable view with fixed sample data, so you can look at all of them.
- Cancel or ignore stale requests so an old response never overwrites a new one.
- Announce changes to assistive tech: status regions on web, accessibility announcements on native.

## Verify

Force each state (throttle the network, return an empty list, throw an error, deny the permission) and look at it. Report which states you actually saw.
