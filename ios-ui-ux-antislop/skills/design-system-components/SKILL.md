---
name: design-system-components
description: Build a small reusable component library or design system with consistent variants, sizes, states, props, tokens and documentation, for web or native apps. Use this skill whenever the same button, input, card or dialog is copy-pasted across screens, when starting a new product's UI kit, when components have inconsistent props or states, or when refactoring styles into shared, themeable building blocks.
---

# Design system components

A design system is tokens plus a small set of components that always behave the same. Start small, build only what screens need, and make every component complete. Tokens come from `design-tokens`.

## Scope

1. Audit existing screens. List repeated patterns and count how often each appears.
2. Build the primitives first, then compose:
   - Foundations: color, type, spacing, radius, elevation, motion tokens.
   - Primitives: Text, Icon, Button, IconButton, Link, Input, Checkbox, Radio, Switch, Select, Textarea.
   - Containers: Card, List item, Dialog, Sheet, Popover, Menu, Tabs, Table.
   - Feedback: Badge, Tag, Tooltip, Toast, Banner, Progress, Skeleton, Empty state.
3. Add a component only when two or more screens need it.

## Anatomy of a good component

- **Variants** for meaning (primary, secondary, ghost, danger), not for decoration. Keep to three or four.
- **Sizes**: small, medium, large with minimum 44px interactive height on touch.
- **States**, all of them: default, hover, focus-visible, pressed, disabled, loading, error, selected where relevant (see `ui-states`).
- **Slots** for icon, label, description rather than boolean flags for every combination.
- **Props**: few, named by intent, with sensible defaults. Pass through standard attributes (class, id, aria, data) to the root element.
- **Accessibility built in**: correct element or role, label requirement enforced, keyboard behavior, focus management for overlays.
- **Theming through tokens**, never hard-coded colors or sizes.
- **Composition over configuration**: prefer small parts that combine (Card, Card.Header, Card.Body) to one component with twenty props.

## Naming and API consistency

- Same prop names across components: `size`, `variant`, `disabled`, `loading`, `invalid`, `onChange`.
- Event handlers follow one convention and one signature style.
- Controlled and uncontrolled modes are both supported for inputs, or the choice is documented.
- Avoid boolean props that conflict (primary and danger together). Use one enum.

## Documentation

- For each component: purpose, when to use and not to use, props table, every variant and state shown on one page, accessibility notes, do and do not examples.
- Keep a living gallery page that renders all components in light and dark, so regressions are visible.
- Record decisions (why this radius, why four variants) next to the tokens.

## Quality

- Visual states are reviewed in light, dark, large text and right-to-left (see `dark-mode-design`, `i18n-and-rtl-ui`).
- Unit-test behavior (keyboard, focus, disabled, controlled value). Visual regression test the gallery.
- Check contrast of every variant against every surface it is allowed on.

## Versioning and change

- Treat names and props as an API. Deprecate before removing, and list changes.
- Tokens change first, components follow. One change updates every screen.
- Remove duplicates as you migrate. A half-adopted system is worse than none.

## Common mistakes

- Building every possible component up front.
- Variants named after looks (blue, big) instead of meaning.
- Components that only work at one width or in one language.
- A "utility" prop that accepts arbitrary styles and defeats the system. Provide a small escape hatch, not a free-for-all.
- Documentation that shows only the default state.
