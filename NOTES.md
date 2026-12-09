# What I checked, and what the agent got wrong

## What the agent got wrong
The original codebase had several silent bugs that did not crash:
- `km_wachter.py` used floor division (`//`) in `wear_percent`, turning 99.3% wear into `0` so nearly-due cars were never flagged.
- `needs_service` defaulted missing `last_service_km` to `0`, treating a car with no reading as having driven its entire odometer since service.
- `fleet_utils.py` multiplied kilometres by `1.609` in `km_to_miles` instead of converting to miles (`* 0.621371`), inflating UK partner distances.
- `fleet_report.py` crashed with `KeyError` on missing `last_service_km` and used `//` for `average_wear`.

## What I checked before I accepted its work
- Ran `pytest` to confirm all 4 unit tests in `test_km_wachter.py` and `test_fleet_report.py` pass, including the new missing-reading test.
- Ran `python3 verify.py` to verify all 11 acceptance checks pass while keeping `SERVICE_INTERVAL_KM = 15000`, `WARN_AT_PERCENT = 80`, and `settings.cfg` untouched.

## What the data actually said
Comparing `broke_down == 1` vs `broke_down == 0` in `fleet_history.csv` (120 cars, 26 breakdowns) showed that `odometer_km` (~53,448 vs ~53,382 km) and `age_years` (~5.8 vs ~5.9 yrs) are nearly identical across both groups. The factors that actually separate breakdowns are `km_since_service` (11,678 vs 7,261 km), `avg_daily_km` (168 vs 131 km/day), and `load_factor` (0.80 vs 0.51).
