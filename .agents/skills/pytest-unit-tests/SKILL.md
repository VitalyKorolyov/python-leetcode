---
name: pytest-unit-tests
description: Write and maintain clear Python unit tests with pytest, including behavior-focused edge cases. Use when adding or improving unit tests in a Python project.
---

# Pytest Unit Tests

Use `pytest` for Python unit tests. Follow the repository's existing test layout, naming, fixtures, and configuration when present. Keep tests focused on externally observable behavior and the contract the code is meant to provide.

## Write useful tests

- Choose cases from the function's inputs, documented behavior, and failure modes. Include meaningful boundary and edge cases such as empty inputs, single-item inputs, boundary values, duplicates, and invalid inputs when the contract defines their handling. Do not add cases that have no distinct behavior to verify.
- Cover normal behavior as well as important exceptional behavior. Assert the result, relevant state changes, or the specified exception. Avoid asserting incidental details such as private call order or exact implementation structure.
- Keep each test small and readable. Use descriptive names that state the scenario and expected outcome. Structure the test so setup, action, and assertion are easy to distinguish.
- Use `pytest.mark.parametrize` when several inputs exercise the same clear rule. Prefer separate tests when setup, expected behavior, or failure meaning differs. Keep parameter values and IDs understandable.
- Use fixtures for shared setup that improves clarity. Keep fixture scope and contents narrow so a reader can see what each test depends on.
- Use mocks only at boundaries to isolate external systems or nondeterministic effects. Prefer real, lightweight domain objects for ordinary logic.
- Avoid duplication, oversized test data, clever helpers, and assertions that obscure the behavior under test. Add a helper only when it makes repeated setup or intent clearer.

## Run and review

Run the focused pytest file or test node first when appropriate, then run the relevant broader suite if the change warrants it. Report commands that could not run and their concrete blocker. Keep tests deterministic and independent so they can run in any order.

Before finishing, check that each important case from the behavior contract is represented, that the test names and assertions are understandable without reverse-engineering the implementation, and that no test relies on unrelated machine state or network access.
