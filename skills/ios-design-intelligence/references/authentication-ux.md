# Authentication UX

Authentication has one truth: **the server says you're signed in**. The UI reflects that and never anticipates it.

## Hard rules

1. Show a success state, and navigate into the app, **only after** receiving and validating a successful authentication response (and persisting the session). Never from a delay, from the tap, or from "credentials look right locally".
2. Client validation improves UX; it never replaces server validation.
3. Failure keeps the user in a recoverable form: data preserved, clear message, retry possible.
4. Never store passwords. Store tokens in the **Keychain**, not `UserDefaults`.
5. Don't reveal whether an account exists (login and reset use the same wording).

## Form behavior

- **Fields:** email (`.textContentType(.username)` or `.emailAddress`, `.keyboardType(.emailAddress)`, no autocapitalization or autocorrect), password (`SecureField`, `.textContentType(.password)` for login, `.newPassword` for signup so the system can suggest strong passwords). Use `.submitLabel(.next)` then `.go`/`.done`, and submit from the keyboard.
- **Validation timing:** don't show errors while the user is still typing the first time. Validate on field exit and on submit; after an error is shown, re-validate live so it clears as soon as it's fixed. On submit with errors: don't send, show all errors, move focus (and VoiceOver focus) to the first invalid field.
- **Email check:** loose and local only: trimmed, no whitespace, exactly one `@`, non-empty local part, domain containing a dot without leading/trailing/double dots, at most 254 chars. Don't write giant regexes that reject valid addresses. Reference rules and fixtures: `tests/reference/algorithms.mjs` (`looksLikeEmail`) and its tests. Swift port is in `examples/login.md`.
- **Password rules (signup):** minimum length first (at least 8; allow long passphrases, including 64+), let people paste, show a strength hint, and avoid arbitrary composition rules. Where possible check against breached-password lists server-side. Follow your product's policy and current NIST guidance (SP 800-63B).
- **Visibility toggle:** an eye button inside the field with label "Show password"/"Hide password" and state. Keep the field's text and focus when toggling. Mask again when the app backgrounds.
- **Inline errors:** below the field, `error` color plus icon (not color alone), announced to VoiceOver. Form-level errors (wrong credentials, network) above the button.

## States

| State | UI |
|---|---|
| Editing | fields enabled, primary button enabled |
| Submitting | fields disabled, button shows spinner ("Signing in"), duplicate taps ignored |
| Failed: invalid credentials | message "Incorrect email or password.", keep email, clear and refocus password |
| Failed: network/timeout | "Couldn't reach the server. Check your connection and try again." Keep both fields |
| Failed: rate-limited | "Too many attempts. Try again in N minutes." Disable submit until then |
| Failed: unverified email | explain, offer "Resend verification email" |
| Failed: server error | generic message, Retry |
| Signed in | session persisted -> brief confirmation if useful (checkmark) -> navigate |

A success state **never** appears for 2FA-pending, unverified, or partially authenticated sessions; show the next step instead.

## Sign in with Apple and social sign-in

- Use `SignInWithAppleButton` (AuthenticationServices). The credential returned on device is **not proof of login**: send the identity token and authorization code to your backend, verify there, and only then create the session.
- Apple provides name/email only on first authorization; store them on first receipt.
- If you offer third-party or social sign-in, App Review expects an equivalent privacy-preserving option such as Sign in with Apple. Check the current guideline (4.8) wording.

## Biometrics and re-auth

Face ID/Touch ID (`LocalAuthentication`) is a **local unlock** convenience for an existing session, not a replacement for server authentication. Provide a passcode/password fallback and handle "not enrolled", "lockout" and "user cancelled" distinctly.

## Password recovery

- Entry point visible on the login form ("Forgot password?").
- Always respond: "If an account exists for that email, we've sent a reset link." (same for unknown emails).
- Reset link opens the app via Universal Links; the reset screen validates the token with the server before showing the form; on success, sign the user in or return to login with a confirmation. Expired/used tokens get a clear message and a new-link option.

## Signup specifics

Ask for the minimum (email + password, or Sign in with Apple). Map server field errors ("email already registered") to the field. After success, follow the verification flow your backend requires before treating the user as fully signed in. If your app allows account creation, it must offer **in-app account deletion** (see `ios-flows`).

## Never

- Show "Welcome back!" before the server responded.
- Use a fixed delay (`sleep`) to simulate sign-in in shipping code.
- Ship demo credentials, hard-coded tokens or an auth bypass flag.
- Log passwords or tokens.

Previews and unit tests may use a test double that returns canned results; compile it out of release builds (`#if DEBUG`) and make it return failures as well as successes.

## Checklist

- [ ] Success only from a verified response; session in Keychain.
- [ ] Each failure type maps to a distinct, helpful state; data preserved appropriately.
- [ ] Autofill, paste, password manager and keyboard submit work.
- [ ] Errors announced to VoiceOver; focus moves to the first problem.
- [ ] Rate limits, offline and timeout handled; button can't stay loading.
- [ ] Reset flow doesn't leak whether an account exists.
