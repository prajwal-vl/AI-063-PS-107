# Input and output specification

## Inputs

CSV inputs are stored in `data/`:

- `properties.csv`
- `residents.csv`
- `events.csv`
- `meter_readings.csv`

`src/parser/csv_loader.py` is the designated CSV loading boundary. Column
schemas and validation rules should be maintained here as they are defined.

## Outputs

Generated reports and other application results belong in `outputs/`.
Report formatting is owned by `src/reports/`; report schemas should be
documented alongside the corresponding report implementation.
