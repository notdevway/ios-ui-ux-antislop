# Processing and loading states

Any operation that takes time or can fail follows the same lifecycle. Build it once, reuse it everywhere.

## Lifecycle

`idle -> running -> succeeded | failed | cancelled -> (idle)`

Invariants:
1. **One in flight.** A second trigger while `running` is ignored (not queued) unless the operation is explicitly idempotent.
2. **Always resolves.** Every path out of `running` is handled: success, error, timeout, cancellation, view disappearing. A spinner must never outlive its operation.
3. **Success is earned.** `succeeded` is set only after the awaited work returned without throwing (and, for server work, after a verified response).
4. **Failure restores usability.** Inputs remain editable, entered data is kept, the error says what happened and what to do, and Retry works.
5. **Ambiguous outcomes are not failures.** If you can't tell whether the server did the work (network dropped after sending), say "checking" and reconcile; don't show failure and invite a double charge.

## Per-scenario guidance

| Scenario | Indicator | Guard and extras | On failure |
|---|---|---|---|
| Login | button spinner, fields disabled | single in-flight, timeout, keep email | message + refocus password if credentials wrong |
| Signup | button spinner | single in-flight, server-side uniqueness errors mapped to the field | inline field error, keep other fields |
| Form submit | button spinner or toolbar `ProgressView` | single in-flight, optimistic UI only if rollback exists | keep form, show error near the button |
| Payment / checkout | full-width "processing" state, back/close disabled while committing | idempotency key, server-side confirmation, reconcile after relaunch | see `checkout-ux.md` |
| Data loading | skeleton (`redacted`) for first load, pull-to-refresh for refresh | keep stale data visible during refresh | inline error with Retry; keep old data if present |
| Image/file upload | determinate progress per file | real byte progress, cancel button, resumable if large | per-file retry, don't lose the queue |
| Background operation | persistent status row or banner | survives navigation; survives app restarts if it must | notification or inline failure with Retry |

## Indicator choices

- **Show progress right away** (standing rule 4 in `ui-screen-rules`). Anything that can take longer than 400 ms shows progress at once; don't hold the indicator back behind a delay. The pressed/loading state on the control appears on the same frame as the tap.
- **Proportionate, not blocking.** For operations that are usually quick, use a light in-place state (the button's own spinner, an inline skeleton row) rather than a full-screen blocking spinner, so a fast result doesn't look like a flash of heavy UI. Resolve in place: the skeleton becomes the content, the spinner becomes the checkmark or the error.
- Unknown duration: `ProgressView()`. Known progress: `ProgressView(value:total:)` tied to real progress. Never fake a progress bar.
- Over about 10 s: explain what's happening, add Cancel.
- Keep layout stable: swap label for spinner inside the same frame.

## Reusable operation state

```swift
import Observation

@MainActor @Observable
final class AsyncOperation<Value: Sendable> {
    enum State { case idle, running, succeeded(Value), failed(Error) }
    private(set) var state: State = .idle
    private var inFlight: Task<Void, Never>?

    var isRunning: Bool { if case .running = state { true } else { false } }

    /// Starts `work` unless one is already running. Returns whether it started.
    @discardableResult
    func run(_ work: @escaping @Sendable () async throws -> Value) -> Bool {
        guard !isRunning else { return false }              // duplicate-submit guard
        state = .running
        inFlight = Task { [weak self] in
            do {
                let value = try await work()
                try Task.checkCancellation()
                self?.state = .succeeded(value)             // only after real success
            } catch is CancellationError {
                self?.state = .idle                         // cancelled: back to a usable state
            } catch {
                self?.state = .failed(error)
            }
        }
        return true
    }

    func cancel() { inFlight?.cancel() }
    func reset() { if !isRunning { state = .idle } }
}
```
Views read `state` and render: running -> indicator and disabled inputs; failed -> message + Retry; succeeded -> next step.

## Timeouts

Network code needs a ceiling so nothing spins forever. Prefer `URLRequest.timeoutInterval` / `URLSessionConfiguration.timeoutIntervalForRequest` for requests, and wrap multi-step work:

```swift
struct TimeoutError: Error {}

func withTimeout<T: Sendable>(_ seconds: Double, _ work: @escaping @Sendable () async throws -> T) async throws -> T {
    try await withThrowingTaskGroup(of: T.self) { group in
        group.addTask { try await work() }
        group.addTask { try await Task.sleep(for: .seconds(seconds)); throw TimeoutError() }
        defer { group.cancelAll() }
        return try await group.next()!
    }
}
```
A timeout on a **write** (payment, order, message) does not prove it failed. Treat it as ambiguous (rule 5): check state with the server using the same idempotency key.

## Idempotency

For anything with side effects (orders, payments, posts), generate one idempotency key per user intent (not per tap or retry) and send it with every attempt, so repeats can't duplicate. Regenerate only when the user starts a new intent.

## Error mapping

Map low-level errors to user language in one place:

| Cause | Message pattern | Action |
|---|---|---|
| No connection | "You're offline. Check your connection and try again." | Retry (and auto-retry when back online if safe) |
| Timeout | "This is taking longer than usual." | Retry or keep waiting |
| Validation (4xx with field info) | field-level message | focus the field |
| Rate limit | "Too many attempts. Try again in a minute." | disable until time passes |
| Server error | "Something went wrong on our side." | Retry |
| Unknown | "Something went wrong. Try again." | Retry; log details |

Never show raw error codes or stack text to users; log them.

## Verification checklist

- [ ] Double-tap does nothing extra.
- [ ] Airplane mode, slow network, timeout, and server error each end in a usable screen.
- [ ] Leaving the screen mid-operation cancels or safely completes it.
- [ ] Success UI appears only after a real success; nothing sets `succeeded` from a timer.
- [ ] After failure the same action can be retried with data preserved.
