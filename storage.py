import csv
from datetime import date, time
from pathlib import Path

from reservations import Reservation


CSV_PATH = Path(__file__).with_name("bookings.csv")


def save_bookings(bookings: list[Reservation]) -> None:
    """Save the bookings."""
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["date", "vehicle", "delivery", "departure", "return"])

        for booking in bookings:
            writer.writerow([
                booking.day.isoformat(),
                booking.vehicle,
                booking.name,
                booking.departure.isoformat(),
                booking.returning.isoformat(),
            ])


def load_bookings() -> list[Reservation]:
    """Read the saved bookings."""
    bookings: list[Reservation] = []

    try:
        with open(CSV_PATH, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)

            for day, vehicle, name, departure, returning in reader:
                bookings.append(Reservation(
                    date.fromisoformat(day),
                    vehicle,
                    name,
                    time.fromisoformat(departure),
                    time.fromisoformat(returning),
                ))
    except FileNotFoundError:
        return []

    return bookings