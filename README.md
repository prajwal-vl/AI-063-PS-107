# AI-063-PS-107
Co-living PG Occupancy, Bed Allocation and Monthly Billing with Meal Plans Engine

## Architecture

The project is organized into layers under `src/`:

- `models/` defines the property, resident, occupancy, and billing domain entities.
- `services/` contains business operations such as allocation, billing, and payments.
- `parser/` loads CSV input and parses commands.
- `repositories/` provides persistence-facing interfaces for domain data.
- `validation/` handles input and business-rule validation.
- `reports/` generates occupancy, billing, and ledger reports.
- `config/` stores rate cards; `utils/` contains shared date, money, and error helpers.

`data/` contains input datasets, `outputs/` is for generated results, and `tests/`
is divided into unit, integration, and edge-case suites. See
[`docs/architecture.md`](docs/architecture.md) for the layer boundaries.
