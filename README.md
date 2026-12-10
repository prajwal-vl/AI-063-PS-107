# AI-063-PS-107
Co-living PG Occupancy, Bed Allocation and Monthly Billing with Meal Plans Engine

## Run the application

From the project root, run:

```bash
python main.py
```

The default billing month is taken from the latest meter-reading month. To
select a month explicitly:

```bash
python main.py --year 2026 --month 1
```

The application loads the four CSV files from `data/`, calculates resident-wise
rent, meal, electricity and add-on charges, and writes reports to `outputs/`.

## Run tests

```bash
python -m pytest -v
```

## Architecture

- `models/` defines domain entities and enumerations.
- `services/` contains business operations such as allocation and billing.
- `parser/` loads and validates CSV input.
- `repositories/` provides persistence-facing interfaces.
- `validation/` handles input and business-rule validation.
- `reports/` generates occupancy, billing, and ledger reports.
- `config/` stores rate cards; `utils/` contains shared date and money helpers.

See `docs/architecture.md` and `docs/business_rules.md` for implementation
boundaries and current billing assumptions. Meal plan aliases and rate-card
prices are provisional and must be confirmed before real billing.
