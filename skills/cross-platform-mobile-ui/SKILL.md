---
name: cross-platform-mobile-ui
description: Build mobile app interfaces with React Native, Flutter or other cross-platform tools that still feel right on both iPhone and Android, covering what to share and what to adapt, navigation, safe areas, gestures, keyboards, lists, text scaling, platform controls and testing on both. Use this skill whenever a mobile app targets iOS and Android from one codebase, when a cross-platform screen feels foreign on one platform, or when translating a native design into React Native or Flutter.
---

# Cross-platform mobile UI

Share logic and structure, adapt feel. People judge an app by how it behaves next to the apps they already use. Standing rules in `ui-screen-rules` apply. Platform specifics live in `ios-ui-build` and `android-material-ui`.

## What to share and what to adapt

| Share | Adapt per platform |
|---|---|
| Data, state, business logic, networking | Navigation chrome (tab bar position, back affordance, titles) |
| Layout structure and content hierarchy | System controls: switches, date pickers, alerts, action menus |
| Design tokens: color roles, spacing, type scale | Typography family and default sizes (system font on each) |
| Copy and states | Haptics, sounds, ripple versus highlight feedback |
| Accessibility labels and order | Gestures: swipe back on iOS, system back on Android |
| Tests of behavior | Status bar, safe area, keyboard handling, permissions flow |

## Navigation

- Use a real navigation library (native stack navigators), not hand-rolled screen swapping. You get native transitions, gestures and back behavior.
- Top-level destinations: tab bar at the bottom on both. Respect platform differences in labels, icons and indicators.
- Android system back must work everywhere (close modal, pop screen, then exit). iOS edge-swipe back must not be disabled without a reason.
- Modals present as sheets on iOS and dialogs or bottom sheets on Android.

## Layout and safe areas

- Respect safe areas on every screen: notch, home indicator, status bar, display cutouts, navigation bar.
- Handle the keyboard: avoid covering the focused input, scroll it into view, dismiss on scroll or tap outside where appropriate.
- Use flex layouts with relative sizing. Avoid absolute sizes derived from one device. Test small phones, large phones and tablets.
- Support landscape or lock orientation deliberately.

## Components

- Prefer platform-native-feeling components or a library that renders native ones. Custom components must meet the same states: pressed, focused, disabled, loading.
- Touch targets 44pt on iOS and 48dp on Android. Use hit slop for small icons.
- Lists: use virtualized lists with stable keys. Add pull to refresh, empty and error states. Avoid nested scrolling of the same direction.
- Text: allow font scaling, test at the largest sizes, and avoid fixed heights on text.
- Images: size explicitly, cache, provide placeholders, and use appropriate resolution.
- Feedback: ripple on Android, opacity or highlight on iOS, plus haptics sparingly.

## Performance

- Keep the JavaScript or UI thread free: heavy work off the main thread, memoize list rows, avoid re-rendering whole screens for small state changes.
- Animate with native-driver or compositor-friendly properties (transform, opacity).
- Measure on a mid-range Android device, not just a flagship phone or the simulator.
- Keep the startup path small: lazy load screens and large assets.

## Accessibility

- Set accessibility labels, roles and states on custom components. Group related elements.
- Test with VoiceOver and TalkBack. Check focus order, announcements for status changes and dynamic type.
- Respect reduce motion and bold text settings. See `accessibility-audit`.

## Testing

1. Run on at least one real iPhone and one real Android device, plus the smallest and the largest simulator.
2. Test light and dark, large text, slow network, offline and permission denial.
3. Test deep links, background and resume, and rotation.
4. Say exactly which devices and settings you tested.
