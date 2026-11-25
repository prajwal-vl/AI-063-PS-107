# Module ownership

| Area | Responsibility |
| --- | --- |
| `src/models/` | Domain entities and enumerations |
| `src/services/` | Occupancy, allocation, billing, payments, and lifecycle rules |
| `src/parser/` | CSV loading and command parsing |
| `src/repositories/` | Persistence access for properties, residents, and ledgers |
| `src/validation/` | Input validation and business-rule validation |
| `src/reports/` | Occupancy, billing, and ledger reports |
| `src/config/` | Rate-card configuration |
| `src/utils/` | Shared money, date, and exception helpers |
| `tests/` | Unit, integration, and edge-case verification |

Keep business decisions in services and domain constraints in models or
validators. Repositories should not own business policy.
