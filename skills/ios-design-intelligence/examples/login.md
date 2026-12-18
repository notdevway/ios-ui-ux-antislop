# Example: login that never fakes success

Illustrates `authentication-ux.md`, `processing-states.md`, `button-system.md`. Swift 5.9+/iOS 17. **Not compiled** when written; treat as a reference to adapt. Uses `Theme`, `Radius`, `Motion`, `PrimaryButtonStyle`, `AnimatedCheckmark`, `withTimeout`/`TimeoutError` from the references.

## Domain and model (no UI)

```swift
import SwiftUI
import Observation

struct Session: Sendable { let accessToken: String; let userID: String }

enum AuthError: Error, Equatable, Sendable {
    case invalidCredentials, emailNotVerified
    case rateLimited(retryAfterSeconds: Int?)
    case offline, timeout, server
}

protocol AuthService: Sendable { func signIn(email: String, password: String) async throws -> Session }
protocol SessionStore: Sendable { func save(_ session: Session) throws }   // Keychain-backed in production

/// Loose local check; the server is the authority. Mirrors tests/reference/algorithms.mjs.
func looksLikeEmail(_ raw: String) -> Bool {
    let s = raw.trimmingCharacters(in: .whitespacesAndNewlines)
    guard !s.isEmpty, s.count <= 254, !s.contains(where: \.isWhitespace) else { return false }
    let parts = s.split(separator: "@", omittingEmptySubsequences: false)
    guard parts.count == 2, !parts[0].isEmpty else { return false }
    let domain = parts[1]
    return domain.contains(".") && !domain.hasPrefix(".") && !domain.hasSuffix(".") && !domain.contains("..")
}

@MainActor @Observable
final class LoginModel {
    enum Phase: Equatable { case editing, submitting, signedIn }

    var email = ""
    var password = ""
    private(set) var phase: Phase = .editing
    private(set) var emailError: String?
    private(set) var formError: String?
    private(set) var passwordFocusTick = 0      // view moves focus when this changes
    private(set) var emailFocusTick = 0

    private let service: AuthService
    private let store: SessionStore
    private let onSignedIn: (Session) -> Void

    init(service: AuthService, store: SessionStore, onSignedIn: @escaping (Session) -> Void) {
        self.service = service; self.store = store; self.onSignedIn = onSignedIn
    }

    func submit() async {
        guard phase == .editing else { return }                // duplicate-submit guard
        emailError = nil; formError = nil

        let trimmed = email.trimmingCharacters(in: .whitespacesAndNewlines)
        guard looksLikeEmail(trimmed) else {
            emailError = "Enter a valid email address."; emailFocusTick += 1; return
        }
        guard !password.isEmpty else {
            formError = "Enter your password."; passwordFocusTick += 1; return
        }

        phase = .submitting
        let pw = password
        do {
            let session = try await withTimeout(20) { [service] in
                try await service.signIn(email: trimmed, password: pw)
            }
            try store.save(session)                            // persist before claiming success
            phase = .signedIn                                  // only now
            onSignedIn(session)
        } catch let error as AuthError {
            phase = .editing
            switch error {
            case .invalidCredentials:
                formError = "Incorrect email or password."; password = ""; passwordFocusTick += 1
            case .emailNotVerified:
                formError = "Verify your email to continue. Check your inbox for the link."
            case .rateLimited(let seconds):
                formError = seconds.map { "Too many attempts. Try again in \(max(1, ($0 + 59) / 60)) min." }
                            ?? "Too many attempts. Try again later."
            case .offline:
                formError = "You're offline. Check your connection and try again."
            case .timeout:
                formError = "This is taking longer than usual. Try again."
            case .server:
                formError = "Something went wrong on our side. Try again."
            }
        } catch is TimeoutError {
            phase = .editing; formError = "This is taking longer than usual. Try again."
        } catch is CancellationError {
            phase = .editing
        } catch {
            phase = .editing; formError = "Couldn't finish signing you in. Try again."
        }
    }
}
```
Behavior to note: wrong credentials keep the email and clear the password; network problems keep both; a failure to persist the session is **not** reported as success.

## View

```swift
struct LoginView: View {
    @State private var model: LoginModel
    @State private var showPassword = false
    @FocusState private var focus: Field?
    @Environment(\.theme) private var theme
    enum Field { case email, password }

    init(model: LoginModel) { _model = State(initialValue: model) }

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 24) {
                VStack(alignment: .leading, spacing: 8) {
                    Text("Welcome back")
                        .font(.system(.largeTitle, design: .serif, weight: .semibold))
                        .foregroundStyle(theme.text)
                        .accessibilityAddTraits(.isHeader)
                    Text("Sign in to continue.").foregroundStyle(theme.textSecondary)
                }

                VStack(alignment: .leading, spacing: 6) {
                    TextField("Email", text: $model.email)
                        .textContentType(.username)
                        .keyboardType(.emailAddress)
                        .textInputAutocapitalization(.never)
                        .autocorrectionDisabled()
                        .submitLabel(.next)
                        .focused($focus, equals: .email)
                        .onSubmit { focus = .password }
                        .fieldBox(error: model.emailError != nil)
                    if let message = model.emailError { InlineError(message: message) }
                }

                HStack {
                    Group {
                        if showPassword { TextField("Password", text: $model.password) }
                        else { SecureField("Password", text: $model.password) }
                    }
                    .textContentType(.password)
                    .textInputAutocapitalization(.never)
                    .autocorrectionDisabled()
                    .submitLabel(.go)
                    .focused($focus, equals: .password)
                    .onSubmit { Task { await model.submit() } }

                    Button { showPassword.toggle() } label: {
                        Image(systemName: showPassword ? "eye.slash" : "eye")
                            .frame(minWidth: 44, minHeight: 44)
                    }
                    .accessibilityLabel(showPassword ? "Hide password" : "Show password")
                }
                .fieldBox(error: model.formError != nil)

                if let message = model.formError { InlineError(message: message) }

                Button { Task { await model.submit() } } label: {
                    switch model.phase {
                    case .editing:    Text("Sign in")
                    case .submitting: HStack(spacing: 8) { ProgressView().tint(theme.onAccent); Text("Signing in") }
                    case .signedIn:   Label("Signed in", systemImage: "checkmark")   // exists only after verified success
                    }
                }
                .buttonStyle(PrimaryButtonStyle())
                .allowsHitTesting(model.phase == .editing)

                // "Forgot password?" navigates to a real reset flow (see authentication-ux.md).
            }
            .padding(20)
            .disabled(model.phase != .editing)
        }
        .scrollDismissesKeyboard(.interactively)
        .background(theme.background.ignoresSafeArea())
        .onChange(of: model.passwordFocusTick) { _, _ in focus = .password }
        .onChange(of: model.emailFocusTick) { _, _ in focus = .email }
        .onChange(of: model.formError) { _, new in
            if let new { AccessibilityNotification.Announcement(new).post() }
        }
        .onChange(of: model.emailError) { _, new in
            if let new { AccessibilityNotification.Announcement(new).post() }
        }
        .sensoryFeedback(.success, trigger: model.phase == .signedIn)
    }
}

private struct InlineError: View {
    let message: String
    @Environment(\.theme) private var theme
    var body: some View {
        Label(message, systemImage: "exclamationmark.circle")
            .font(.footnote)
            .foregroundStyle(theme.error)
    }
}

private extension View {
    func fieldBox(error: Bool) -> some View { modifier(FieldBox(error: error)) }
}
private struct FieldBox: ViewModifier {
    let error: Bool
    @Environment(\.theme) private var theme
    func body(content: Content) -> some View {
        content
            .padding(.horizontal, 14).frame(minHeight: 50)
            .background(theme.surface, in: RoundedRectangle(cornerRadius: Radius.control, style: .continuous))
            .overlay(RoundedRectangle(cornerRadius: Radius.control, style: .continuous)
                .strokeBorder(error ? theme.error : theme.borderStrong, lineWidth: 1))
    }
}
```

## Test double (previews and unit tests only)

```swift
#if DEBUG
/// Compiled out of release builds. Never inject this in a shipping build.
struct PreviewAuthService: AuthService {
    var outcome: Result<Session, AuthError>
    func signIn(email: String, password: String) async throws -> Session {
        try await Task.sleep(for: .milliseconds(600))      // realistic latency for previews
        return try outcome.get()
    }
}
#endif
```
Write unit tests against `LoginModel` with a service that returns each `AuthError` and assert: no `.signedIn` on any failure, `password` cleared only for invalid credentials, a second `submit()` during `.submitting` does nothing, and a store failure never yields `.signedIn`.
