# Checkout and payment UX

Two principles: **the payment provider and your backend decide the outcome, never the UI**, and **payment logic is separate from visual components**.

## Architecture

```
Views (dumb)  <-  CheckoutModel (state machine)  ->  PaymentProvider (Apple Pay / card SDK)
                                                  ->  OrdersAPI (your backend: quote, order, status)
```
- Views render a `CheckoutState` and send intents (`pay()`, `retry()`, `cancel()`). They contain no payment rules.
- `CheckoutModel` is testable without UI. `PaymentProvider` and `OrdersAPI` are protocols so you can swap providers and test failures.
- The backend is the source of truth for prices, tax, shipping, discounts and final paid status. The client displays the server's quote; it doesn't recompute the charge.
- Digital goods and subscriptions consumed in the app generally must use in-app purchase (StoreKit); physical goods and services can use Apple Pay or a card provider. Check the current App Review guidelines (section 3.1).
- Use the provider's SDK for card entry/Apple Pay so raw card numbers never touch your servers or logs, and never store card numbers or CVC yourself.

## Statuses (never conflate them)

| Status | Meaning | UI | User can leave? |
|---|---|---|---|
| **Pending** | order created, nothing submitted | summary + Pay button | yes |
| **Processing** | payment submitted, outcome **not yet confirmed** | progress, "Confirming your payment", no Pay button | warn; the order continues server-side |
| **Successful** | provider confirmed **and** backend recorded as paid | confirmation, order number, receipt info | yes |
| **Failed** | definitively not paid (declined, authentication failed) | reason in plain words, Retry, change payment method | yes |
| **Cancelled** | user backed out of the payment sheet before authorizing | neutral message, cart intact, no error tone | yes |

Rules:
- Success only after confirmation from the provider **and** the backend's order status = paid. An optimistic client success is a bug.
- A network error or timeout **after** submitting is *not* Failed. Remain Processing, reconcile with `orderStatus` using the same order and idempotency key, and tell the user what's happening. Only the server can promote Processing to Successful or Failed.
- Don't tell the user "you were not charged" unless the server says so. If unknown: "We're confirming your payment. You'll get an email either way."
- If the app is killed during Processing, on next launch fetch the order's real status before showing anything.
- Disable Pay while Processing; use an idempotency key per order so retries can't double-charge.

## Screen anatomy

1. **Product summary:** items with name, variant, quantity (stepper if editable), line price. Thumbnails optional, never required.
2. **Price breakdown** (ledger style, tabular numerals): Subtotal, Discount (negative, with the code or reason), Shipping, Tax, **Total** (largest). All from the server quote; recompute through the server when anything changes (quantity, address, code).
3. **Discounts:** code field with Apply (own loading/error/success state: "Code SPRING10 applied: -$5.00" or "That code isn't valid or has expired."). Show how to remove it.
4. **Shipping:** address (autofill/Contacts-friendly fields), delivery option with price and date range. Validate server-side; show unavailable options with the reason.
5. **Payment method:** Apple Pay button first when available (`PayWithApplePayButton`), then saved/other methods. Show only the last 4 digits and brand of saved cards.
6. **Pay button:** states the amount, "Pay $42.18". It remains the single primary action. Terms/refund links nearby.
7. **Confirmation:** status, order number, summary, delivery estimate, receipt email note, and a next step (track order, continue shopping). Make it screenshot-friendly.

## Money handling

- Represent amounts as integer **minor units** plus currency code from the backend; format for display with `Decimal` and the currency format style. Respect each currency's minor-unit exponent (JPY has none, some currencies have three). Never use `Double` for money.
- Show currency clearly when ambiguous. Totals shown must equal what will be charged.

## Apple Pay notes

With `PKPaymentAuthorizationController` or the SwiftUI Apple Pay button, the payment sheet stays open until your delegate calls its completion handler. Call it with success only **after** your backend has processed the payment token and confirmed the charge; call it with a failure result otherwise, so the sheet shows the real outcome. Test in the sandbox.

## Failure copy

| Cause | Message | Actions |
|---|---|---|
| Card declined | "Your card was declined. Try another card or payment method." | Change method, Retry |
| Authentication failed/not completed | "We couldn't verify the payment." | Retry |
| Insufficient funds (if the provider reports it) | still prefer a neutral "declined" message | Change method |
| Network after submit | "We're confirming your payment." (Processing) | Wait; check status |
| Out of stock / price changed | explain what changed, show updated total | Review and confirm again |
| Server error before submit | "We couldn't start your payment. Nothing was charged." only if the server confirms no charge | Retry |

## Checklist

- [ ] Five statuses exist and render differently; no "success" without server-confirmed paid.
- [ ] Network drop after submit leaves Processing and reconciles; app relaunch recovers.
- [ ] One idempotency key per order; Pay can't be double-tapped.
- [ ] Prices/tax/shipping come from the server quote; money isn't a `Double`.
- [ ] Views contain no payment logic; provider and API are protocols.
- [ ] Accessible: statuses announced, totals readable, large text OK.
- [ ] Never claim a payment succeeded or "you weren't charged" without confirmation. Never simulate payments in shipping builds.
