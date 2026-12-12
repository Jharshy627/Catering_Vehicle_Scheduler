"""Store bookings and check for conflicts."""

from dataclasses import dataclass
from datetime import date, time


@dataclass
class Reservation:
    """One booking for a delivery vehicle."""

    day: date
    vehicle: str
    name: str
    departure: time
    returning: time

    def overlaps(self, other: "Reservation") -> bool:
        """Check if two bookings overlap on the same vehicle."""
        return (
            self.day == other.day
            and self.vehicle == other.vehicle
            and self.departure < other.returning
            and other.departure < self.returning
        )
