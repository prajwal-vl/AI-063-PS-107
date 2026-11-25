# Architecture

The application uses a layered Python package structure:

1. **Models** hold domain data and shared enumerations.
2. **Services** implement business operations over the domain.
3. **Repositories** isolate persistence from business operations.
4. **Parser** loads CSV data and parses application commands.
5. **Validation** checks external input and business invariants.
6. **Reports** format occupancy, billing, and ledger information.
7. **Config and utilities** provide shared configuration and helpers.

The `data/` directory holds source CSV files, while generated files belong in
`outputs/`. `main.py` is the application entry point. Tests are grouped by
unit, integration, and edge-case scope under `tests/`.

Dependencies should flow toward the domain: models remain independent;
services may use models, repositories, validation, configuration, and utilities;
and the entry point composes the application components.
