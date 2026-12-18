# Example: checkout state machine with honest payment states

Illustrates `checkout-ux.md` and `processing-states.md`. Swift 5.9+/iOS 17. **Not compiled** when written. Payment logic lives in `CheckoutModel`; the views only render state and send intents.

## Domain

```swift
import SwiftUI
import Observation

struct Money: Equatable, Sendable {
    let minorUnits: Int
    let currencyCode: String
    var exponent = 2                       // use the provider's minor-unit rules per currency
    var formatted: String { (Decimal(minorUnits) / pow(Decimal(10), exponent)).formatted(.currency(code: currencyCode)) }
}

struct OrderQuote: Equatable, Sendable {
    struct Line: Equatable, Sendable, Identifiable { let id: String; let title: String; let amount: Money }
    let orderID: String                    // created by the backend, with its quote
    let lines: [Line]
    let subtotal: Money
    let discount: Money?                   // shown as a negative line
    let shipping: Money
    let tax: Money
    let total: Money                       // what will be charged, computed by the server
}

enum PaymentFailure: Equatable, Sendable { case declined, authenticationFailed, other(String) }

enum CheckoutState: Equatable, Sendable {
    case pending(OrderQuote)                              // nothing submitted
    case processing(OrderQuote, note: String?)            // submitted, outcome NOT yet confirmed
    case succeeded(orderID: String)                       // provider confirmed AND backend says paid
    case failed(OrderQuote, PaymentFailure)               // definitively not paid; safe to retry
    case cancelled(OrderQuote)                            // user backed out before authorizing
}

enum ProviderResult: Sendable { case authorized(reference: String), cancelled, declined, authenticationFailed }
enum ServerOrderStatus: Sendable { case paid, pending, failed }

protocol PaymentProvider: Sendable {
    func authorize(orderID: String, amount: Money, idempotencyKey: String) async throws -> ProviderResult
}
protocol OrdersAPI: Sendable {
    func status(orderID: String) async throws -> ServerOrderStatus
}
```

## Model

```swift
@MainActor @Observable
final class CheckoutModel {
    private(set) var state: CheckoutState
    private let provider: PaymentProvider
    private let orders: OrdersAPI
    /// One key per order intent. Persist it (with the order ID) so a relaunch reuses it.
    private let idempotencyKey: String

    init(quote: OrderQuote, provider: PaymentProvider, orders: OrdersAPI,
         idempotencyKey: String = UUID().uuidString) {
        self.state = .pending(quote)
        self.provider = provider; self.orders = orders; self.idempotencyKey = idempotencyKey
    }

    func pay() async {
        let quote: OrderQuote
        switch state {
        case .pending(let q), .failed(let q, _), .cancelled(let q): quote = q   // retry is allowed
        case .processing, .succeeded: return                                    // duplicate-tap guard
        }

        state = .processing(quote, note: nil)
        do {
            switch try await provider.authorize(orderID: quote.orderID, amount: quote.total, idempotencyKey: idempotencyKey) {
            case .cancelled:            state = .cancelled(quote)
            case .declined:             state = .failed(quote, .declined)
            case .authenticationFailed: state = .failed(quote, .authenticationFailed)
            case .authorized:           await reconcile(quote)     // provider says OK; the backend decides
            }
        } catch {
            // Ambiguous: the request may or may not have reached the provider. Never show failure here.
            await reconcile(quote)
        }
    }

    /// Call on launch if an order was in flight when the app was killed.
    func resume() async {
        if case .processing(let quote, _) = state { await reconcile(quote) }
    }

    private func reconcile(_ quote: OrderQuote) async {
        state = .processing(quote, note: "Confirming your payment")
        for delay in [1.0, 2.0, 4.0, 8.0, 8.0] {
            if let status = try? await orders.status(orderID: quote.orderID) {
                switch status {
                case .paid:    state = .succeeded(orderID: quote.orderID); return
                case .failed:  state = .failed(quote, .other("The payment didn't go through.")); return
                case .pending: break
                }
            }
            try? await Task.sleep(for: .seconds(delay))
            if Task.isCancelled { return }
        }
        // Still unknown. Say so; do not claim success or failure.
        state = .processing(quote, note: "This is taking longer than usual. We'll email you once it's confirmed.")
    }
}
```
Properties worth testing: a thrown error after `authorize` never produces `.failed` or `.succeeded` by itself; `.succeeded` happens only when `orders.status` returns `.paid`; two concurrent `pay()` calls submit once; `.cancelled` keeps the cart and allows another attempt.

## Views (render only)

```swift
struct CheckoutView: View {
    @State private var model: CheckoutModel
    @Environment(\.theme) private var theme

    init(model: CheckoutModel) { _model = State(initialValue: model) }

    var body: some View {
        ScrollView {
            VStack(alignment: .leading, spacing: 24) {
                StatusBanner(state: model.state)
                if let quote = quote(for: model.state) { Ledger(quote: quote) }
                if case .succeeded(let orderID) = model.state {
                    Text("Order \(orderID)").font(.system(.title2, design: .serif)).monospacedDigit()
                }
            }
            .padding(20)
        }
        .background(theme.background.ignoresSafeArea())
        .safeAreaInset(edge: .bottom) { payBar }
        .task { await model.resume() }
        .onChange(of: model.state) { _, new in
            AccessibilityNotification.Announcement(StatusBanner.message(for: new)).post()
        }
    }

    private func quote(for state: CheckoutState) -> OrderQuote? {
        switch state {
        case .pending(let q), .processing(let q, _), .failed(let q, _), .cancelled(let q): q
        case .succeeded: nil
        }
    }

    @ViewBuilder private var payBar: some View {
        switch model.state {
        case .pending(let q), .cancelled(let q):
            Button("Pay \(q.total.formatted)") { Task { await model.pay() } }
                .buttonStyle(PrimaryButtonStyle()).padding(20)
        case .failed:
            Button("Try again") { Task { await model.pay() } }
                .buttonStyle(PrimaryButtonStyle()).padding(20)
        case .processing:
            HStack(spacing: 8) { ProgressView().tint(theme.onAccent); Text("Confirming payment") }
                .font(.headline).foregroundStyle(theme.onAccent)
                .frame(maxWidth: .infinity, minHeight: 50)
                .background(theme.accent.opacity(0.7), in: RoundedRectangle(cornerRadius: Radius.control, style: .continuous))
                .padding(20)
        case .succeeded:
            EmptyView()
        }
    }
}

struct Ledger: View {
    let quote: OrderQuote
    @Environment(\.theme) private var theme
    var body: some View {
        VStack(spacing: 10) {
            ForEach(quote.lines) { row($0.title, $0.amount) }
            Rectangle().fill(theme.border).frame(height: 1)
            row("Subtotal", quote.subtotal)
            if let d = quote.discount { row("Discount", Money(minorUnits: -abs(d.minorUnits), currencyCode: d.currencyCode, exponent: d.exponent)) }
            row("Shipping", quote.shipping)
            row("Tax", quote.tax)
            Rectangle().fill(theme.borderStrong).frame(height: 1)
            row("Total", quote.total, emphasized: true)
        }
        .accessibilityElement(children: .contain)
    }
    private func row(_ title: String, _ amount: Money, emphasized: Bool = false) -> some View {
        HStack {
            Text(title)
            Spacer()
            Text(amount.formatted).monospacedDigit()
        }
        .font(emphasized ? .system(.title3, design: .serif, weight: .semibold) : .body)
        .foregroundStyle(emphasized ? theme.text : theme.textSecondary)
    }
}

struct StatusBanner: View {
    let state: CheckoutState
    @Environment(\.theme) private var theme

    static func message(for state: CheckoutState) -> String {
        switch state {
        case .pending:                 "Review your order"
        case .processing(_, let note): note ?? "Processing your payment"
        case .succeeded:               "Payment confirmed"
        case .failed(_, let failure):
            switch failure {
            case .declined:             "Your card was declined. Try another payment method."
            case .authenticationFailed: "We couldn't verify the payment. Try again."
            case .other(let text):      text
            }
        case .cancelled:               "Payment cancelled. Your cart is unchanged."
        }
    }

    var body: some View {
        Label(Self.message(for: state), systemImage: icon)
            .font(.headline)
            .foregroundStyle(tint)
    }
    private var icon: String {
        switch state {
        case .pending: "bag"
        case .processing: "clock"
        case .succeeded: "checkmark.circle"
        case .failed: "exclamationmark.triangle"
        case .cancelled: "xmark.circle"
        }
    }
    private var tint: Color {
        switch state {
        case .succeeded: theme.success
        case .failed: theme.error
        case .processing: theme.warning
        default: theme.text
        }
    }
}
```
"Cancelled" says the cart is unchanged, which is true client-side; it does not claim "you weren't charged".

## Test doubles (previews/unit tests only)

```swift
#if DEBUG
struct StubProvider: PaymentProvider {
    var result: Result<ProviderResult, Error>
    func authorize(orderID: String, amount: Money, idempotencyKey: String) async throws -> ProviderResult { try result.get() }
}
actor StubOrders: OrdersAPI {
    var script: [ServerOrderStatus]
    init(script: [ServerOrderStatus]) { self.script = script }
    func status(orderID: String) async throws -> ServerOrderStatus { script.isEmpty ? .pending : script.removeFirst() }
}
#endif
```
Cover: declined, authentication failed, user cancel, provider throws then server says `.paid`, provider throws then never confirms, relaunch with `.processing`.
