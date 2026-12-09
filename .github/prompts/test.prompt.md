---
description: Run tests
argument-hint: "type"
---

Uruchom testy w naszym repozytorium przez wykonanie polecenia:
- `bin/test` jeżeli nie podano typu (zmienna `${input:type}` jest pusta),
- `bin/tun_tests-${input:type}` jeżeli użytkownik przekazał parametr z nazwą konkretnego testu.
