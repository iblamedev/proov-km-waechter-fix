"""Nightly fleet-health summary report for Vossberg Mobility."""

from km_wachter import SERVICE_INTERVAL_KM, needs_service, wear_percent
from config_loader import get_setting, load_settings
from log_util import flush_log, log
import fleet_utils


def car_wear(car: dict) -> float | None:
    """Return wear percentage for a car, or None if last_service_km is missing."""
    last = car.get("last_service_km")
    if last is None:
        return None
    return wear_percent(car["odometer"] - last, SERVICE_INTERVAL_KM)


def fleet_summary(fleet: list[dict]) -> dict[str, int | float]:
    """Compute fleet count, due count, and average wear across cars with readings."""
    total_wear = 0.0
    wear_count = 0
    due = 0
    for car in fleet:
        wear = car_wear(car)
        if wear is not None:
            total_wear += wear
            wear_count += 1
        if needs_service(car):
            due += 1
    average = total_wear / wear_count if wear_count else 0.0
    return {"count": len(fleet), "due": due, "average_wear": average}


def print_report(fleet: list[dict]) -> None:
    """Print and log the nightly fleet-health report."""
    settings = load_settings()
    log(get_setting(settings, "report_title", "Nightly fleet report"))
    summary = fleet_summary(fleet)
    print(f"Fleet: {summary['count']} cars")
    print(f"Due for service: {summary['due']}")
    print(f"Average wear: {summary['average_wear']:.1f}%")
    total_km = sum(car["odometer"] for car in fleet)
    miles = fleet_utils.km_to_miles(total_km)
    print(f"Fleet distance: {fleet_utils.format_number(miles)} miles")
    flush_log(get_setting(settings, "log_file", "km_wachter.log"))
