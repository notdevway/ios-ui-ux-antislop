---
name: navigation-bar-styles
description: Choose and build bottom navigation bars and tab bars for mobile apps in a range of styles (minimal, frosted glass, floating, pill highlight, center action, gradient, outline, top indicator, curved, dock), with sizing, labels, active states, safe areas, accessibility and platform conventions. Use this skill whenever a mobile app needs a tab bar or bottom navigation, when the current navigation looks dated or generic, when asked for a floating, glass or premium bottom bar, or when deciding what goes in the bar.
---

# Navigation bar styles

The bar is the most visited component in a mobile app, so style it deliberately, but never at the cost of clarity. What belongs in the bar is covered in `navigation-and-ia`; this skill covers form.

## Content rules (all styles)

- 3 to 5 destinations. Four is the sweet spot. A center action counts as one item.
- Every item has an icon and a visible label. Icon-only bars hide meaning.
- Same icon style across items (all outline or all filled). Active uses the filled version or an accent, plus a second cue (pill, indicator, weight), never color alone.
- Touch target at least 44pt (48dp on Android) for the full cell, spacing between cells.
- Labels at least 11-12pt on native bars, 13px on web. Short words, one line.
- Respect the home indicator and system gesture areas. Keep a bottom safe-area margin.
- Badge counts are small, high contrast and capped (99+).

## The styles

| Style | Look | Best for | Notes |
|---|---|---|---|
| Minimal clean | Full-width white or surface bar, thin top hairline, outline icons, accent on active | Most apps, content-first | The safest default |
| Frosted glass | Translucent blurred bar over content, active item tinted | Media, photo, premium apps | Needs a tint for legibility (`glass-and-depth-ui`) |
| Floating detached | A rounded bar inset from the screen edges with a soft shadow | Premium, commerce, lifestyle | Add bottom padding to content so nothing hides behind it |
| Pill highlight | Active item sits in a soft pill with an icon and label | Friendly, clear | Pill uses a light tint of the accent |
| Center action | A raised circular button in the middle, two items each side | Create-first apps (post, scan, add) | Reserve it for the one primary creation action |
| Gradient bold | Saturated gradient bar with white icons | Playful brands only | Keep to one hue family. Avoid purple-to-pink defaults (`color-palette-recipes`) |
| Outline icons | Thin line icons, small underline for active | Light, elegant | Make sure thin icons keep 3:1 contrast |
| Top indicator | Thin accent line above the active tab | Information apps, dashboards | Clean and unambiguous |
| Curved background | Bar with a smooth notch or curve around the center button | Distinct brand moment | Do not use curves that reduce the touch area |
| Dock | Rounded floating dock with magnified or highlighted active icon | Spatial, tablet, launcher-like apps | Works best with 4-5 equal items |

## Specs to start from

| Property | Value |
|---|---|
| Bar height | 56-64px plus safe area (80-90px total on modern iPhones) |
| Floating bar | Inset 16-20px from the sides, 12px above the safe area, height 64-72px, radius 28-36px |
| Icon | 24px, stroke 1.75-2px |
| Label | 11-13px, weight 600 on active, 500 inactive |
| Active color | Accent (deep) on light, pale tint on dark, with a pill or indicator |
| Inactive color | Muted text color, at least 4.5:1 on the bar |
| Center button | 56-64px circle, overlaps the bar by 16-24px, shadow, icon in on-accent color |
| Transition | 150-250ms ease-out on the pill or indicator sliding to the new tab |

## Behavior

- Tapping the active tab scrolls to the top or pops to the root of that tab.
- Each tab keeps its own navigation state. Switching tabs is instant, with an optional short cross-fade.
- Hide the bar on deeper screens only when the task needs the space (full-screen editors, media). Keep it on browsing flows.
- Hiding on scroll down and showing on scroll up is acceptable for content feeds, but never hide it while the person is tabbing between destinations.

## Platform conventions

- **iOS:** a system tab bar gives you blur, safe area handling and accessibility for free. Customize colors and icons first. Build a custom floating bar only when the design requires it, and replicate the accessibility traits.
- **Android:** a Material 3 navigation bar with an active indicator pill is the default. Use a navigation rail on wider windows (`android-material-ui`).
- **Web:** `nav` with a list of links, `aria-current="page"` on the active link, and a fixed position with safe-area padding.

## Accessibility

- Labels and roles: tab bar semantics, selected state exposed.
- Focus order left to right (mirrored for right-to-left languages).
- Contrast for icons and labels in both active and inactive states, in light and dark.
- Reduced motion: slide the indicator with a quick fade instead of a long movement.

## Check

1. Can you reach every destination with one thumb on a large phone?
2. Is the active tab obvious in grayscale?
3. Does the content scroll clear of the bar, with nothing hidden?
4. Does it work at the largest text size and in landscape?
