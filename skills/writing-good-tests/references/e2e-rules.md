# Rules for browser end-to-end tests

These rules cover tests that drive the real running app in a real browser: Playwright, Cypress, and Capybara system or feature specs. Each rule is a review check. **Flag** means don't write it. **Write instead** shows what to write.

**E1. Test only the journeys users rely on.** Write one end-to-end test per critical journey: the core flow of the feature and any path where a failure costs money, safety or data. Flag end-to-end tests for validation messages, formatting, or the branches of a single component or function; test those at the lowest level that shows them, using `rules.md`.

**E2. One journey per test, with checkpoints along the way.** The title names who does what and what they get: "customer books a table and sees it in their upcoming bookings". A test may check several things, as long as each check is something the user sees at a step of that one journey. Flag a test that covers two unrelated journeys, a check the title doesn't cover, and a check on markup the user can't see, such as a CSS class or a `data-*` attribute. Check the visible text or state instead.

*Write instead:*
```ts
test("customer books a table and sees it in their upcoming bookings", async ({ page }) => {
  await page.goto("/restaurants/olive-tree")
  await page.getByLabel("Party size").selectOption("4")
  await page.getByRole("button", { name: "Book 7:30pm" }).click()
  await expect(page.getByText("Booking confirmed")).toBeVisible()

  await page.getByRole("link", { name: "My bookings" }).click()
  await expect(page.getByRole("listitem").first()).toContainText("Olive Tree, 7:30pm")
})
```

**E3. Find elements the way a user does.** Use role, label and visible text: `getByRole`, `getByLabel`, `getByText`, or Capybara's `click_button` and `fill_in` with visible labels. A test id is the last resort, for an element with no accessible name. Flag CSS classes, element ids, XPath, `nth-child` and selectors tied to DOM structure.

*Flag → write instead:*
```ts
page.locator("button.btn-primary.js-book")  →  page.getByRole("button", { name: "Book 7:30pm" })
```

**E4. Wait for what the user would see, never for time.** Flag `waitForTimeout`, `sleep`, `cy.wait(<number>)` and other fixed delays. Use assertions that wait on their own until a visible outcome appears, such as `await expect(locator).toBeVisible()`, raising the assertion's timeout if the app is slow by design. Flag retries added to make a flaky test pass; find the cause instead.

**E5. Each test creates its own data.** Create the records a test needs through the API or a test fixture, with values unique to that test. Flag tests that depend on dev seed records, on data another test created, or on the order tests run in. Use made-up people and details only, never anything that could identify a real person.

*Flag → write instead:*
```ts
await page.getByLabel("Restaurant").fill("Olive Tree")
→
const restaurant = await createRestaurant(request, { name: `Test Restaurant ${randomUUID()}` })
await page.getByLabel("Restaurant").fill(restaurant.name)
```

**E6. Run the real stack; fake only third parties.** The test runs against the real frontend, backend and database. Third-party services such as email, SMS, payments and outside APIs are never called for real: the test environment points them at a fake or sandbox, such as a local mock server, test credentials or the provider's test mode. If the test environment can't do that yet, say so in your report as a blocker for running the test. Flag intercepting the app's own API calls (`page.route` or `cy.intercept` on our own endpoints) to return canned data.

**E7. Log in once and reuse the session.** Save the signed-in state in setup and reuse it, for example Playwright's `storageState`. Only a test about signing in goes through the sign-in screen. Flag tests that fill in the sign-in form at the start of every test.

**E8. Keep test code stupid simple.** Flag `if`, `try` / `catch`, loops, branching helpers, and expected answers worked out in test code, such as reading every row's attributes and searching them to decide where an item should be. Assert the visible outcome directly instead. A step that "might" be needed means the app state isn't fixed. Fix the state in setup instead: for example, set the cookie that hides a consent banner rather than writing "if the banner shows, dismiss it".

**E9. Name, add, delete and prove tests as in `rules.md`.** Rule 3 (plain names in the code's and product's own words, no jargon), rule 7 (never edit an existing test in place; leave it or delete it and write a new one) and rule 15 (make sure every test can fail, including an `await` on every Playwright `expect`) apply to end-to-end tests too.
