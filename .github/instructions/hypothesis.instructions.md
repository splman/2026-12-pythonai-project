---
applyTo: "tests/**/*.py"
---

## Hypothesis

- Use Hypothesis for property-based tests of behavior that should hold over a
  range of valid inputs.
- Define inputs with `hypothesis.strategies` and use `@given` to express the
  property; constrain strategies to the valid input domain.
- Assert general invariants rather than specific generated examples. Ensure
  tests remain independent of example ordering and do not rely on fixed
  random seeds.
- Prefer precise strategies to excessive filtering or `assume`, so generated
  cases are useful and shrinking can produce clear counterexamples.
- For `unittest.TestCase` integration, follow
  `unittest.instructions.md`; keep property tests in `tests/`.
