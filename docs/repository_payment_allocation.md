# Repository, payment and allocation workflows

## Repositories
The SQLite repositories persist JSON-serialized domain records. The default database is `data/ps107.db`; tests should pass a temporary database path. Repositories provide save, get, list and delete operations where relevant.

## Ledger and payments
A monthly bill is posted as a `CHARGE`. Each successful payment is posted as a `PAYMENT`. The ledger balance is charges minus payments. Status is `UNPAID`, `PARTIAL`, `PAID`, or `OVERPAID`.

## Bed allocation and waitlist
A bed can be allocated only when it exists in the selected room and is `AVAILABLE`. Allocation changes the bed to `OCCUPIED` and creates an occupancy record. The waitlist is FIFO by request date (entry ID breaks ties); only entries with `WAITING` status are eligible.

## Important integration note
The service functions currently operate on domain objects and in-memory collections. The repository classes provide persistence primitives; the CLI workflow can wire these together in a later integration step. Confirm any project-specific database schema and payment policy with the team before production use.
