# Mapping iOS conventions to other frameworks

These are starting points. Library APIs change, so check the framework's current docs.

## React Native / Expo
- Navigation: React Navigation (native stack and bottom tabs) or Expo Router. Prefer the **native stack** so you get real iOS push transitions, large titles and swipe-back.
- Safe areas: `react-native-safe-area-context` (`SafeAreaView`/`useSafeAreaInsets`), not hard-coded paddings.
- Text scaling: don't disable `allowFontScaling`; set sensible `maxFontSizeMultiplier` only where layout truly breaks.
- Dark mode: `useColorScheme()` plus a theme object with semantic color names (background, label, separator, accent).
- Lists: `FlatList`/`FlashList`, with `refreshControl`, and `keyboardShouldPersistTaps="handled"` in forms.
- Keyboard: `KeyboardAvoidingView` (behavior `padding` on iOS) or a keyboard-aware scroll view.
- Haptics: `expo-haptics`. Icons: an SF Symbols wrapper (e.g. `expo-symbols`) on iOS.
- Press feedback: `Pressable` with a pressed style; hit targets via `hitSlop` or padding to reach 44 pt.

## Flutter
- Use **Cupertino** widgets for iOS-feeling apps (`CupertinoApp`, `CupertinoTabScaffold`, `CupertinoNavigationBar`, `CupertinoSliverNavigationBar` for large titles, `CupertinoActionSheet`, `CupertinoAlertDialog`, `CupertinoListSection.insetGrouped`).
- If you use Material, set platform-adaptive widgets (`.adaptive` constructors) so controls look native on iOS.
- Safe areas: `SafeArea`; text scale: respect `MediaQuery.textScalerOf`; dark mode: `CupertinoThemeData` with `CupertinoDynamicColor`.
- Check swipe-back works (`CupertinoPageRoute`) and sheets use `showCupertinoModalPopup` / modal sheets.

## UIKit
- `UINavigationController`, `UITabBarController`, `UISheetPresentationController` (detents), `UICollectionView` compositional layout with `UIListContentConfiguration`, `UIAccessibility` APIs, `UIFontMetrics` for scaled custom fonts.

## SwiftUI
See `swiftui-patterns.md`.
