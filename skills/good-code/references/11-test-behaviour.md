# 11. Test behaviour, not implementation

Tests pin what the code promises, so a refactor stays green. For how to write each test, use the `writing-good-tests` skill.

## While writing

**1. Test the promise, including its edges.** Every rule with a threshold gets tests on both sides of it. Every way a function can fail gets a test.

*Flag* — only a value far from the line:
```python
def test_large_order_gets_a_discount(self):
    self.assertEqual(10, discount_percent(order_of(50_000)))
```

*Write instead* — both sides of the line:
```python
def test_orders_from_two_hundred_pounds_get_a_discount(self):
    self.assertEqual(10, discount_percent(order_of(20_000)))

def test_orders_just_under_two_hundred_pounds_pay_full_price(self):
    self.assertEqual(0, discount_percent(order_of(19_999)))
```

**2. Mocks only at real boundaries:** network, time, third parties. Flag mocking your own code.

**3. Prove it's wired up.** A unit with green tests and no caller is not done. Flag new code that nothing calls.

## When reviewing

- Would a pure refactor break the tests? Then they pin the implementation.
- What could break in production while the suite stays green?
- Would the test still pass if the function returned nothing, or a constant?
- Are fakes checked against the real contract? Do tests control time and randomness?
- Agents: model quality is proven by evals; a stubbed suite only proves the plumbing.
