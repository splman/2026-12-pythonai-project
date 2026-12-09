---
applyTo: "features/**/*.feature,features/steps/**/*.py"
---

## Behavior-driven development

- Use Behave for behavior-driven tests. Keep `.feature` files in `features/`
  and step definitions in `features/steps/`.
- Write scenarios in concise, user-facing Given/When/Then language and focus
  each scenario on an observable behavior.
- Keep feature-specific step definitions in separate `*_steps.py` files;
  place shared steps in a feature-specific common step file.
- Keep step functions focused on connecting a Gherkin step to application
  behavior and assertions.
- Do not add docstrings to Behave step modules or step functions.
- Keep each step body focused and do not insert blank lines within it.
