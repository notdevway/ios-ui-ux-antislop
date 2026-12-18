# Button and interaction system

**Rule zero: a button that looks tappable must do something real.** If an action isn't available, disable it and say why nearby, or leave it out. Never ship a button with an empty or placeholder handler.

## Tokens used

Radius `Radius.control` (10), min height 50 for prominent buttons and 44 for others, label font `.headline`, colors from the theme, motion from `animation-system.md`.

```swift
enum Radius { static let control: CGFloat = 10; static let card: CGFloat = 20 }
```

## Variants and states

| Variant | Use | Look |
|---|---|---|
| Primary | the one main action | filled `accent`, label `onAccent` |
| Secondary | alternative actions | `borderStrong` outline or tinted fill |
| Text | low-emphasis, inline | `accent` label, no container |
| Icon | toolbars, rows | 44 pt hit area (`icon-system.md`) |
| Floating action | the single creation action of a screen, only if it truly is the main action | 56 pt circle, bottom trailing, above tab bar, labeled for accessibility |
| Destructive | irreversible actions | `role: .destructive`, `error` color, always confirmed |
| Confirmation | commits a decision | specific verb: "Delete plant", "Pay $42.18" |
| Toggle | on/off settings | system `Toggle`; instant effect or optimistic with rollback |

Every variant has: **default, pressed, disabled, loading, success, error**. Disabled means reduced emphasis plus an explanation when the reason isn't obvious. Prefer keeping a submit button enabled and showing validation on tap over a silently disabled one.

## Styles (press feedback, state transitions)

```swift
struct PressableButtonStyle: ButtonStyle {
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .scaleEffect(configuration.isPressed && !reduceMotion ? 0.97 : 1)
            .opacity(configuration.isPressed ? 0.85 : 1)
            .animation(Motion.press, value: configuration.isPressed)
    }
}

struct PrimaryButtonStyle: ButtonStyle {
    @Environment(\.theme) private var theme
    @Environment(\.isEnabled) private var isEnabled
    @Environment(\.accessibilityReduceMotion) private var reduceMotion

    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.headline)
            .foregroundStyle(theme.onAccent)
            .frame(maxWidth: .infinity, minHeight: 50)
            .background(theme.accent.opacity(isEnabled ? 1 : 0.35),
                        in: RoundedRectangle(cornerRadius: Radius.control, style: .continuous))
            .scaleEffect(configuration.isPressed && !reduceMotion ? 0.98 : 1)
            .opacity(configuration.isPressed ? 0.9 : 1)
            .animation(Motion.press, value: configuration.isPressed)
    }
}

struct SecondaryButtonStyle: ButtonStyle {
    @Environment(\.theme) private var theme
    @Environment(\.isEnabled) private var isEnabled
    func makeBody(configuration: Configuration) -> some View {
        configuration.label
            .font(.headline)
            .foregroundStyle(theme.accent)
            .frame(maxWidth: .infinity, minHeight: 50)
            .overlay(RoundedRectangle(cornerRadius: Radius.control, style: .continuous)
                .strokeBorder(theme.borderStrong, lineWidth: 1))
            .opacity(isEnabled ? (configuration.isPressed ? 0.7 : 1) : 0.4)
            .animation(Motion.press, value: configuration.isPressed)
    }
}
```

## ActionButton: async action with honest states

Runs a real `async throws` action, blocks duplicate taps, shows loading, shows success **only if the action returned without throwing**, shows the error and allows retry, and always leaves the loading state.

```swift
enum ActionPhase: Equatable { case idle, running, succeeded, failed(String) }

struct ActionButton: View {
    let title: String
    var successTitle = "Done"
    var role: ButtonRole?
    let action: () async throws -> Void

    @Environment(\.theme) private var theme
    @State private var phase: ActionPhase = .idle
    @State private var task: Task<Void, Never>?
    @State private var successCount = 0
    @State private var failureCount = 0

    var body: some View {
        VStack(spacing: 8) {
            Button(role: role) { start() } label: { label }
                .buttonStyle(PrimaryButtonStyle())
                .motion(Motion.standardSpring, value: phase)
            if case .failed(let message) = phase {
                Label(message, systemImage: "exclamationmark.triangle")
                    .font(.footnote)
                    .foregroundStyle(theme.error)
                    .transition(.opacity)
            }
        }
        .sensoryFeedback(.success, trigger: successCount)
        .sensoryFeedback(.error, trigger: failureCount)
        .onDisappear { task?.cancel() }
    }

    @ViewBuilder private var label: some View {
        switch phase {
        case .idle:      Text(title)
        case .failed:    Text("Try again")
        case .running:   HStack(spacing: 8) { ProgressView().tint(theme.onAccent); Text("Working") }
        case .succeeded: Label(successTitle, systemImage: "checkmark")
        }
    }

    @MainActor private func start() {
        switch phase {
        case .running, .succeeded: return          // duplicate-tap guard
        case .idle, .failed: break
        }
        phase = .running
        task = Task { @MainActor in
            do {
                try await action()
                try Task.checkCancellation()
                phase = .succeeded
                successCount += 1
                AccessibilityNotification.Announcement(successTitle).post()
                try? await Task.sleep(for: .seconds(1.2))
                if !Task.isCancelled { phase = .idle }
            } catch is CancellationError {
                phase = .idle
            } catch {
                phase = .failed(error.localizedDescription)
                failureCount += 1
                AccessibilityNotification.Announcement("Failed. \(error.localizedDescription)").post()
            }
        }
    }
}
```
Notes: `.motion` is the Reduce Motion-aware helper from `animation-system.md`. Pass a real action (for example `{ try await model.save() }`). Pair it with `withTimeout` from `processing-states.md` for network calls so the button can never spin forever. Customize copy ("Working") per context ("Signing in", "Paying").

## Destructive and confirmation buttons

```swift
Button("Delete plant", role: .destructive) { askConfirm = true }
    .confirmationDialog("Delete \(plant.name)?", isPresented: $askConfirm, titleVisibility: .visible) {
        Button("Delete", role: .destructive) { Task { await model.delete(plant) } }
    } message: { Text("This can't be undone.") }
```
If the action can be undone, skip the dialog and offer Undo instead (toast/snackbar with a timeout of several seconds); confirmation fatigue is real.

## Toggle that talks to a server

```swift
struct SyncedToggle: View {
    let title: String
    @Binding var isOn: Bool
    let commit: (Bool) async throws -> Void
    @Environment(\.theme) private var theme
    @State private var pending = false
    @State private var errorMessage: String?

    var body: some View {
        VStack(alignment: .leading, spacing: 4) {
            Toggle(title, isOn: Binding(
                get: { isOn },
                set: { newValue in
                    let old = isOn
                    isOn = newValue; pending = true; errorMessage = nil
                    Task { @MainActor in
                        defer { pending = false }
                        do { try await commit(newValue) }
                        catch { isOn = old; errorMessage = "Couldn't update \(title.lowercased()). Try again." }
                    }
                }))
            .disabled(pending)
            if let errorMessage { Text(errorMessage).font(.footnote).foregroundStyle(theme.error) }
        }
    }
}
```

## Floating action button (use sparingly)

```swift
.safeAreaInset(edge: .bottom, alignment: .trailing) {
    Button { showAdd = true } label: {
        Image(systemName: "plus").font(.title2.weight(.semibold))
            .foregroundStyle(theme.onAccent).frame(width: 56, height: 56)
            .background(theme.accent, in: Circle())
    }
    .buttonStyle(PressableButtonStyle())
    .elevation(.two)
    .padding(20)
    .accessibilityLabel("Add plant")
}
```
Prefer a toolbar "+" or a primary button when the screen has a list; iOS users expect toolbar actions. One FAB per screen, never on top of content that needs to be tapped.

## Checklist

- [ ] The handler does real work (or the button is disabled/absent).
- [ ] Pressed, disabled, loading, success, error all designed and reachable.
- [ ] Duplicate taps ignored; loading always resolves; success only after the action returned.
- [ ] 44 pt hit area; labeled for VoiceOver; Reduce Motion respected.
- [ ] Verb label that says what will happen.
