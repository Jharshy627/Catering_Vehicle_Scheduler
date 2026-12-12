from datetime import date
from reservations import Reservation
from PyQt6.QtGui import QStandardItem, QStandardItemModel
from PyQt6.QtWidgets import QAbstractItemView, QWidget
from storage import load_bookings, save_bookings
import csv

class CateringController:
    """Run the catering screen."""

    def __init__(self, window: QWidget) -> None:
        """Set up the vehicle list and table."""
        self.window = window
        self.window.vehicleBox.addItems(["Vehicle 1", "Vehicle 2"])

        self.table = QStandardItemModel()
        self.window.reservationTable.setModel(self.table)
        self.window.reservationTable.setEditTriggers(
            QAbstractItemView.EditTrigger.NoEditTriggers
        )

        self.reservations: list[Reservation] = []
        try:
            self.reservations = load_bookings()
        except (OSError, ValueError, csv.Error):
            self.window.statusLabel.setText("Could not open saved bookings.")
            self.window.reserveButton.setEnabled(False)
        self.window.reserveButton.clicked.connect(self.reserve)
        self.window.calendar.selectionChanged.connect(self.show_reservations)
        self.window.vehicleBox.currentTextChanged.connect(self.show_reservations)
        self.show_reservations()

    def show_reservations(self) -> None:
        """Show bookings for this date and vehicle."""
        day = self.window.calendar.selectedDate().toPyDate()
        vehicle = self.window.vehicleBox.currentText()

        self.table.clear()
        self.table.setHorizontalHeaderLabels(["Delivery", "Departure", "Return"])

        for booking in self.reservations:
            if booking.day == day and booking.vehicle == vehicle:
                self.table.appendRow([
                    QStandardItem(booking.name),
                    QStandardItem(booking.departure.strftime("%I:%M %p")),
                    QStandardItem(booking.returning.strftime("%I:%M %p")),
                ])

    def reserve(self) -> None:
        """Add a booking."""
        name = self.window.deliveryName.text().strip()
        day = self.window.calendar.selectedDate().toPyDate()
        vehicle = self.window.vehicleBox.currentText()
        departure = self.window.departureTime.time().toPyTime()
        returning = self.window.returnTime.time().toPyTime()

        if name == "":
            self.window.statusLabel.setText("Enter a delivery name.")
            return

        if day < date.today():
            self.window.statusLabel.setText("Choose today or a later date.")
            return

        if returning <= departure:
            self.window.statusLabel.setText("Return time must be after departure.")
            return

        booking = Reservation(day, vehicle, name, departure, returning)

        for existing_booking in self.reservations:
            if booking.overlaps(existing_booking):
                self.window.statusLabel.setText("That vehicle is already booked.")
                return

        try:
            save_bookings(self.reservations + [booking])
        except (OSError, csv.Error):
            self.window.statusLabel.setText("Could not save the booking.")
            return
        self.reservations.append(booking)
        self.show_reservations()
        self.window.deliveryName.clear()
        self.window.statusLabel.setText("Booking added.")