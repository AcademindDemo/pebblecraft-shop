---
paths:
  - "tests/**"
---

# Test Conventions

- Run the suite with pytest
- Build orders with the factories in tests/factories.py
- Never call the real payment API in a test; use the fake_payments fixture
