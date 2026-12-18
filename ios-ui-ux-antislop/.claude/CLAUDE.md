# Working on iOS ui-ux-antislop

@../AGENTS.md

## Standing UI rules

These apply to every screen, page or component you build or change in this repository, including examples and docs.

<!-- ten-rules:start -->
1. Every tap target is at least 44pt (44px on the web).
2. Body text and text fields are at least 16px.
3. A label sits close over its own field, fields have more space between them, and groups more again.
4. Anything that takes longer than 400ms shows progress right away.
5. No list or menu over about seven items without grouping it.
6. Text contrast is at least 4.5:1 against its background.
7. Related settings sit together in one container.
8. The most important items go first or last.
9. The app handles the complexity: smart defaults, no busywork for people.
10. Flows with steps show how close people are to done.
<!-- ten-rules:end -->

## Repository conventions

- One canonical copy of every skill lives in `skills/<name>/`. Never fork a skill per platform; adapt installation instead (`scripts/install.sh`).
- After editing the ten rules in `skills/ui-screen-rules/SKILL.md`, run `python3 scripts/sync_rules.py`.
- Before finishing: `python3 scripts/validate_repo.py`, `node --test tests/algorithms.test.mjs`, `python3 scripts/contrast_check.py skills/ios-design-intelligence/themes/*.json`.
- Never claim code compiles or runs unless you ran it.
