---
description: Run tests
argument-hint: "type"
---

Uruchom testy w naszym repozytorium:
- Jeśli nie wskazano typu testów, użyj `bin/run_tests.bat`.
- Jeśli wskazano unittest lub Hypothesis, użyj
  `python -m unittest discover -s tests -v`.
- Jeśli wskazano BDD, użyj `python -m behave`; pełny zestaw, w tym doctesty,
  uruchom przez `bin/run_tests.bat`.
