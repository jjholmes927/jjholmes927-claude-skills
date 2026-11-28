# Rules for writing tests

These rules cover unit, integration and component tests. Browser end-to-end tests use `e2e-rules.md` instead.

Each rule is a review check. **Flag** means don't write it. **Write instead** shows what to write. The examples show where the line sits: flag anything that breaks a rule, not only code that looks like an example.

**1. Test only what needs testing.** Flag tests of framework or library behaviour rather than our code (a declared validation, a plain getter, a constant), tests of situations the app can't reach, tests of incidental logging or third-party analytics, and tests that repeat what another test already covers.

*Flag* — this checks the schema library, not our code:
```ts
it("requires an email", () => {
  expect(userSchema.shape.email.isOptional()).toBe(false)
})
```

*Flag* — a log line nothing depends on:
```ts
it("logs when a booking is created", …)
```

*Write instead:* delete the test. Keep tests for behaviour someone relies on, such as "frees the slot when a booking is cancelled".

**2. Test at the lowest level that shows the behaviour.** Flag a request, controller or integration test whose behaviour lives entirely in one function, model or service; test it there directly. Integration tests are for behaviour that only exists when the pieces run together.

**3. Name tests in plain, full sentences, using the code's own words.**
- A test of a specific unit names it exactly: `describe("InvoiceTotals")` and `describe("#total")`, or in Ruby `describe Billing::InvoiceTotals`.
- A test of user-facing behaviour describes it the way a user would: "shows the total after a discount code is applied".
- Use the names the code and the product use. Flag synonyms, such as calling a `Booking` an "appointment" when the code says `Booking`.
- Flag jargon and agent wording: "happy path", "sad path", "edge case", "regression", "SUT", "should correctly handle", "works as expected", "properly", "verifies that", "ensures", "guards against", "hands over".

*Flag → write instead:*
```ts
it("handles the empty case correctly")  →  it("returns 0 for an invoice with no lines")
```

**4. Structure tests as what / when / does.** The outer `describe` says what is tested. A nested `describe` or `context` says when the behaviour happens ("when the discount code has expired"). The `it` says what the code does ("returns the full price"). Flag flat lists of tests that mix several situations, and `it` titles that carry the "when" themselves while sibling tests share the same condition.

Setup shared by the tests in a "when" belongs to that "when": in `beforeEach` inside the `describe` in JavaScript, and in `before` or `let` inside the `context` in Ruby. Flag the same setup repeated at the top of several tests that share a condition. Each test body should hold only its expect.

In frameworks without nesting (pytest, Go), group a "when" in a class or put it in the test name: `test_returns_full_price_when_code_expired`.

*Flag → write instead* — the "when" hides at the end of the title:
```ts
it("returns the full price when the code has expired")
→
describe("when the discount code has expired", () => {
  it("returns the full price", …)
```

*Write instead* — each "when" holds its own setup, and each test holds one expect:
```ts
describe("InvoiceTotals", () => {
  describe("when the invoice has a 10% discount code", () => {
    let totals: InvoiceTotals
    beforeEach(() => {
      totals = new InvoiceTotals(invoiceWith({ lines: [lineOf(100)], code: "TEN" }))
    })

    it("returns a subtotal of 100", () => {
      expect(totals.subtotal).toBe(100)
    })

    it("returns a total of 90", () => {
      expect(totals.total).toBe(90)
    })
  })
})
```

**5. Each test checks one behaviour, with one specific expect.** Flag an `it` or `test` with more than one `expect` or assertion, including compound matchers chained with `.and` and `aggregate_failures` blocks. One `expect { … }.to change { … }` counts as one expect.

The one expect must also be narrow. Flag an assertion on a large piece of state: a whole response body, a full object or record, `toEqual` on a large object, `toMatchObject` or `have_attributes` with many keys, or a snapshot. These check many fields at once, most unrelated to the title, so they break on unrelated changes and hide which field matters. Write a separate test for each field that matters to the behaviour. Fields that matter to nothing need no test. A short list compared in order, such as the ids a query returns, counts as one narrow expect.

*Flag* — one expect, but it checks the whole record:
```ts
it("creates the booking", async () => {
  expect(await bookings.create(request)).toEqual({
    id: expect.any(String),
    slotId: "s1",
    status: "confirmed",
    createdAt: expect.any(Date),
  })
})
```

*Write instead:*
```ts
describe("when the slot is free", () => {
  let booking: Booking
  beforeEach(async () => {
    booking = await bookings.create(request)
  })

  it("confirms the booking", () => {
    expect(booking.status).toBe("confirmed")
  })

  it("books the requested slot", () => {
    expect(booking.slotId).toBe("s1")
  })
})
```

**6. The test checks exactly what its title says.** Flag a test whose assertion checks something different from, narrower than or broader than its title, such as "creates an invoice and emails the customer" that only checks the invoice. Something worth checking that the title doesn't mention gets its own test.

**7. Only add and delete tests; never edit existing ones.** In the diff, flag any existing `it` or `test` block that the change modifies instead of deleting: new or changed assertions, new or changed setup, or a reworded title over a body that partly stays. Whether the test gains a behaviour or the behaviour it describes has changed, the fix is the same: delete the old test and write a new one. The only exception is a mechanical update with unchanged behaviour, such as following a renamed method or factory.

*Flag* — an existing test reworded instead of a new one added:
```diff
-  it("raises when the payment fails", …)
+  it("retries once when the payment provider times out", …)
```

*Write instead:* keep the old test if it is still true, and add the new one beside it.

Why the rule matters: when an agent edits existing tests to fit its own change, the tests stop proving anything.

**8. Don't test for absence without a reason.** Flag tests that only assert something does *not* happen (`not.toHaveBeenCalled`, `not_to`, `toBeNull`, "does not …"), unless that behaviour could realistically cause a bug, such as a duplicate charge or showing one user's data to another.

*Write instead:* delete the "X no longer happens" test, and add one test for each new behaviour.

Why the rule matters: each change should state plainly which behaviours it adds and which it removes.

**9. Keep test code stupid simple.** Flag `if`, `switch`, ternaries, `try` / `rescue`, loops that build assertions, helpers with branching, and expected values computed by reimplementing the code under test. A table of inputs and expected outputs that generates one plain test per row is allowed when it reads better than separate tests. Flag a table only if a row needs its own setup or the table hides what each test checks. It must be obvious what a test does, with no chance of the test itself being buggy.

*Flag → write instead* — a condition inside a stub:
```ts
const send = vi.fn((attempt: number) => (attempt === 1 ? 503 : 200))
→
const send = vi.fn().mockReturnValueOnce(503).mockReturnValue(200)
```

**10. Test external behaviour, not internals.** Check only what the module exposes to its callers or users: return values, saved records, emitted events or messages, requests sent to external services, and what a component renders. Flag tests tied to how the module does its work:
- calling private methods or reading internal state, such as `send(:private_method)` or `instance_variable_get` in Ruby, or unexported functions and private fields in JavaScript
- asserting which of our collaborators were called, how often or in what order, when the outcome is visible some other way
- asserting intermediate objects the module builds along the way
- checking a component's internal state or the props it passes to its children, instead of what the user sees

These tests break when the code is refactored without any change in behaviour. Assert the outcome a caller or user can observe. If nothing outside the module can observe it, it probably doesn't need a test.

*Flag* — reaching into a private cache:
```ts
it("caches the exchange rate", async () => {
  await rates.get("GBP")
  expect(rates["cache"].has("GBP")).toBe(true)
})
```

*Write instead:* assert what a caller sees, such as "fetches the rate from the provider once for two lookups", with the provider stubbed at the HTTP boundary.

**11. Never fake our own code; stub it only as a last resort.** A fake is a hand-written stand-in for one of our classes, modules, hooks or components: an object literal that imitates our `BookingStore`, or a `vi.mock` / `jest.mock` of one of our own files. Always flag these; the test should use the real code. Stubbing our own code (`vi.spyOn(ourModule, …)`, `allow(OurService).to receive(...)`, `instance_double` of our classes) is allowed only when there is no feasible alternative. When an alternative exists, flag the stub and name the alternative: use the real code, or stub the external boundary it depends on. External boundaries are fine to fake or stub: HTTP (MSW, WebMock, nock), browser APIs, third-party SDKs and the clock.

*Flag* — a hand-written stand-in for our own store:
```ts
const store = { openBookings: async () => [booking] } as unknown as BookingStore
```

*Write instead:* create a real `BookingStore` and add the booking to it. If the store talks to a database, use the test database, or fake the driver or network underneath it.

*Don't flag* — this stubs HTTP at the network boundary:
```ts
server.use(http.get("https://rates.example/api", () => HttpResponse.json({ GBP: 1.17 })))
```

**12. Test the edges as well as the main case.** When the code has a threshold, a branch, optional or invalid input, or a call that can fail, write a test for each side of it: the values either side of a threshold, empty or missing input, invalid input, and what happens when a dependency fails. Flag a behaviour with a threshold or failure mode that only has a test for its main case.

*Flag → write instead* — free delivery starts at £50, but only one side is tested:
```ts
it("charges no delivery for a £60 order")
→
describe("when the order total is £49.99", () => {
  it("charges £4.95 delivery", …)
})

describe("when the order total is £50.00", () => {
  it("charges no delivery", …)
})
```

**13. Make every test deterministic and independent.** A test gives the same result on every run, in any order, alone or alongside the others. Flag reading the real clock (`new Date()`, `Date.now()`, `Time.now`), unseeded randomness, real network calls, fixed sleeps, and state that leaks between tests: module-level variables a test changes, records left in a shared database, fake timers or stubs that are never restored.

*Write instead:* fake the clock (`vi.useFakeTimers()` with `vi.setSystemTime`, or `travel_to` in Ruby), pass fixed ids and seeds, stub the network boundary, and build fresh state in `beforeEach`.

**14. Show only the values that matter, inside the test.** Every value a test's check depends on is visible in the test or in its enclosing `describe` / `context` setup. Everything else comes from a builder or factory default. Flag a test that checks a value coming from shared seed data or a fixture file the reader can't see, and setup that spells out fields the test doesn't care about, hiding the one that matters.

*Flag → write instead:*
```ts
const invoice = {
  id: "inv_1",
  customerId: "c_9",
  currency: "GBP",
  issuedAt: new Date("2026-03-01"),
  lines: [lineOf(30), lineOf(25)],
}
expect(new InvoiceTotals(invoice).subtotal).toBe(55)
→
const invoice = invoiceWith({ lines: [lineOf(30), lineOf(25)] })
expect(new InvoiceTotals(invoice).subtotal).toBe(55)
```

**15. Make sure every test can fail.** Flag an async check without `await` (an unawaited `expect(…).resolves` or Playwright `expect`), a check inside a callback that might never run, an `expect` with no matcher, and a test with no check at all. Before finishing, see each new test fail once: in test-driven development that is the failing-test step; otherwise break the behaviour briefly, run the test, and put the code back. If the tests can't be run, say so in your report.
