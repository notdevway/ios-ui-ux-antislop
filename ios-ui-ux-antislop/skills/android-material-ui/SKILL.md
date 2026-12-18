---
name: android-material-ui
description: Build Android app screens with Jetpack Compose and Material 3 that feel native, with correct navigation, theming, dynamic color, typography, adaptive layouts, edge-to-edge display, touch targets, states and accessibility. Use this skill whenever creating or reviewing an Android screen, a Compose component, a Material 3 theme, Android navigation, or when the person asks for an Android version of an iOS design.
---

# Android UI with Material 3

Standing rules in `ui-screen-rules` apply. Android target size is 48dp, which satisfies rule 1. Follow Android conventions instead of copying iOS patterns. Do not claim code compiles or looks right unless you built and ran it.

## Structure

- One `Activity`, Compose for UI, a navigation graph for screens. Use state hoisting: screens take state and callbacks, a `ViewModel` owns state and exposes it as a `StateFlow` collected with lifecycle awareness.
- Wrap screens in `Scaffold` with a top app bar, bottom bar or rail, snackbar host and floating action button as needed.
- Enable edge-to-edge and handle system bar insets with `WindowInsets` padding so content never hides under bars.
- Support predictive back and the system back gesture. Do not draw your own back arrow on top-level screens.

## Navigation

| Pattern | Use |
|---|---|
| Navigation bar (bottom) | 3-5 top-level destinations on phones. Labels always visible or on the selected item |
| Navigation rail | Medium widths (tablets, foldables, landscape) |
| Navigation drawer | Many destinations, usually on large screens. A permanent drawer on expanded widths |
| Top app bar | Title, navigation icon (back or menu), at most a few actions with overflow menu for the rest |
| Tabs | Switching views of the same content, not top-level destinations |
| FAB | The single most important creation action on a screen. Extended FAB when a label helps |

Choose by window size class (compact, medium, expanded), not by device name.

## Theme

- Build the theme with `MaterialTheme(colorScheme, typography, shapes)`.
- Use color roles (`primary`, `onPrimary`, `surface`, `surfaceVariant`, `outline`, `error`, `tertiary` and their containers). Never hard-code hex in components.
- Offer dynamic color on Android 12 and later (`dynamicLightColorScheme` and `dynamicDarkColorScheme`) with a custom fallback scheme for older devices and for brands that require fixed colors.
- Dark theme follows the system. Test both.
- Typography: use the Material type roles (display, headline, title, body, label). Body text 16sp at least for reading. Use `sp` for text and `dp` for sizes so font scaling works.
- Shapes: use the shape scale, and keep it consistent across components.

## Components

- Prefer Material 3 components (`Button`, `FilledTonalButton`, `OutlinedButton`, `TextButton`, `Card`, `ListItem`, `TextField`, `Dialog`, `ModalBottomSheet`, `Snackbar`, `Chip`, `Switch`, `SegmentedButton`) over custom ones.
- One filled button per screen section. Secondary actions use tonal, outlined or text buttons.
- Lists use `LazyColumn` with stable keys. Never render long lists in a plain `Column`.
- Touch targets at least 48dp (`Modifier.minimumInteractiveComponentSize()` for small icons).
- Dialogs for decisions, bottom sheets for supplementary actions, snackbars for brief non-blocking feedback with one optional action.
- Ripple and state layers come with Material components. Keep them.

## Layout and adaptivity

- Compact width: single pane. Medium and expanded: list-detail or two panes, centered max content width for reading.
- Handle orientation and font scale up to 200% without clipping. Test with large display size too.
- Use `Modifier.windowInsetsPadding` or Scaffold padding values, and apply `imePadding()` on screens with text fields.

## States

Model screen state as a sealed type (loading, content, empty, error) and render each (see `ui-states`). Show progress with `CircularProgressIndicator` or `LinearProgressIndicator`, skeletons for lists. Retry actions live next to the error.

## Accessibility

- `contentDescription` on icons that carry meaning, `null` on decorative ones.
- Merge descendants for composite rows (`Modifier.semantics(mergeDescendants = true)`), expose roles with `Role`, and state with `stateDescription`.
- Test with TalkBack, largest font size, and keyboard or switch access. See `accessibility-audit`.

## Motion

Use Material motion: short, purposeful transitions (`AnimatedVisibility`, shared element transitions, container transform for navigation). Respect the system animation scale setting.

## Mapping an iOS design

| iOS | Android |
|---|---|
| Tab bar | Navigation bar |
| Large title navigation bar | Top app bar (medium or large, collapsing) |
| Sheet | Modal bottom sheet or dialog |
| Swipe back | System back and predictive back |
| Action sheet | Menu or bottom sheet |
| Segmented control | Segmented button |
| SF Symbols | Material Symbols |
| Dynamic Type | Font scale in sp |

## Before you finish

Run the app on a small phone and a tablet size, in light and dark, with large font scale and TalkBack on. State what you ran and what you did not.
