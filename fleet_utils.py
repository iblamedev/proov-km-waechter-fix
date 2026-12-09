"""Shared formatting and unit-conversion helpers for KM-Waechter."""

KM_TO_MILES = 0.621371


def km_to_miles(km: float) -> float:
    """Convert kilometres to miles."""
    return km * KM_TO_MILES


def format_number(value: float) -> str:
    """Format a floating-point number to one decimal place."""
    return f"{value:.1f}"


def format_percent(value: float) -> str:
    """Format a percentage as an integer string."""
    return f"{value:.0f}%"
