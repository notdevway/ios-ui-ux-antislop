---
name: search-and-filter-ux
description: Design search boxes, results, filters, sorting, facets, suggestions and saved searches for apps, catalogs, inboxes and dashboards on web and mobile. Covers query handling, typo tolerance, empty results, filter UI patterns, applied-filter chips, sort defaults, pagination or infinite scroll, and performance. Use this skill whenever a list can be searched, filtered or sorted, when search returns poor or confusing results, or when filter panels become crowded.
---

# Search and filter UX

People search when they know what they want and filter when they are exploring. Support both, make the current state obvious, and always give a way out of "no results". Related: `ui-states` for empty and loading, `form-ux` for inputs.

## Search box

- Visible, easy to find, wide enough for a typical query. A magnifier icon alone is acceptable only where space is tight, and it opens the full field.
- Placeholder shows an example of what can be searched ("Search orders, customers, invoices"). Do not rely on the placeholder as the label.
- Submit with Enter or the search key. Provide a clear (x) button when text is present.
- Keep the query in the field after results load so it can be edited.
- Autofocus only when search is the main task of the screen. Do not pop the keyboard unexpectedly.
- Use a search input type and a search keyboard action on mobile.

## Suggestions and recent searches

- Suggest as people type, after 2-3 characters, with a short debounce. Show at most about eight, highlighting the matching part.
- Include recent searches on focus, with a way to clear them.
- Make suggestions keyboard navigable. Do not let a late response replace what the person already selected.
- Scope clearly (all, this folder, this project) and show the scope near the box.

## Matching and results

- Tolerate typos, case, accents, plural forms and extra whitespace. Match on beginnings of words and common synonyms.
- Rank by relevance, then by recency or popularity. Say what the default order is.
- Show enough in each result to choose: title, key facts, a thumbnail if it helps. Highlight matched text.
- Show the result count when it is reliable. Keep the query visible in the heading ("24 results for blue jacket").
- Preserve scroll position and filters when the person goes to a result and comes back.

## No results

- Echo the query, say nothing matched, and offer concrete next steps: check spelling, remove a filter (one tap to clear all), broaden the term, show popular items.
- If filters caused it, show which ones and let them be removed from the message.
- Never show a blank screen or a bare "No results".

## Filters

| Pattern | Use for |
|---|---|
| Chips or tabs | Few mutually exclusive options (All, Unread, Starred) |
| Checkbox group | Multiple choices from a short list |
| Range slider with numeric fields | Price, date, size, with typed input as well |
| Select or segmented control | One choice from a known set |
| Date range picker | Time windows, with presets (Today, Last 7 days) |
| Search within a long facet | Brand, tag or location lists with many values |

- Show applied filters as removable chips above the results, plus "Clear all".
- Show counts per option when they are cheap and accurate. Hide or disable options that would give zero results, with a reason.
- Apply instantly when results are fast. Otherwise batch changes with an Apply button, and show the pending count on it.
- On phones, open filters in a full-height sheet with a sticky "Show N results" button. Keep sort one tap away.
- Remember the last used filters when it helps, and say so.

## Sorting and paging

- Default sort fits the task (relevance for search, newest for feeds, name for directories). Show the active sort.
- Paginate with numbered pages for goal-oriented lists, "Load more" or infinite scroll for browsing. Infinite scroll needs a footer path, a way back to the top and preserved position.
- Keep the page stable while loading more. Show a skeleton or spinner at the end, not a jump.

## Performance and correctness

- Debounce requests, cancel stale ones, and never let an old response overwrite a newer query.
- Show loading feedback within 400ms.
- Make results and filter state shareable through the URL on the web.
- Make the full flow work with a keyboard and screen reader: announce result counts and changes in a status region.
