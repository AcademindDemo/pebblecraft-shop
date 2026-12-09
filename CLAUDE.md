# Pebblecraft Shop

## Commands
- Test: pytest
- Format: ruff format <file>

## Layout
- web/ storefront
- api/ order API
- tests/ test suites
- migrations/ database migrations

## Rules
- Prices are whole cents, never floats
- Every new API route gets a test in tests/
- Never edit a merged migration
