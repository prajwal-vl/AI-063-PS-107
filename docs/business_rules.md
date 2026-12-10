# Billing rules implemented in the current workflow

The following rules are implemented by `src/services/monthly_billing.py` using
this repository's sample CSV files and provisional `rate_cards.py` settings.
Confirm provisional pricing and any policy assumptions with the project team
before using the reports as actual resident invoices.

## Rent

- Rent is selected by room type and AC/non-AC category from `rate_cards.py`.
- Joining and leaving dates are inclusive.
- Partial-month rent is prorated by the number of occupied calendar days in the
  billing month.

## Meals

- Meal subscription events are read from `events.csv`.
- Subscription dates are inclusive and partial-month charges are prorated.
- The sample event labels are `STANDARD` and `PREMIUM`; the current provisional
  aliases map these to `TWO_MEALS` and `FULL`, respectively.
- The alias mapping and underlying prices require confirmation before final use.

## Electricity

- Monthly room consumption cost is `(current_reading - previous_reading) * rate_per_unit`.
- The supplied sample contains one cumulative meter row per room per month.
- That month's cost is spread evenly across calendar days. Each day's cost is
  divided equally among residents occupying the room on that date.
- Cost for vacant days is recorded as unallocated electricity.
- Multiple meter rows for the same room and month are rejected until the input
  format defines separate meter-reading periods.

## Add-ons

- An `ADDON` event is charged once when its `start_date` falls within the
  billing month. Its `amount` is treated as the one-time charge.
- Confirm this timing rule if add-ons are intended to be recurring or prorated.

## Reports

- `outputs/billing_YYYY-MM.csv` contains one row per resident.
- `outputs/billing_summary_YYYY-MM.csv` contains monthly totals and unallocated
  electricity.
- Currency is INR and monetary values are rounded to two decimal places.
