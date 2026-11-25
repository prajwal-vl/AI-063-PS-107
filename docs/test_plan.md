# Test plan

- **Unit tests** in `tests/unit/` cover individual services and domain behavior.
- **Integration tests** in `tests/integration/` cover workflows across layers.
- **Edge-case tests** in `tests/edge_cases/` cover mandatory and boundary cases.
- Shared fixtures belong in `tests/fixtures/`; shared pytest setup belongs in
  `tests/conftest.py`.

Run the suite with `python -m pytest`.
