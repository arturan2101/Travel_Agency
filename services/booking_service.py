import uuid
from typing import List, Optional

from models.booking import Booking, BookingStatus
from services.base_repository import JsonRepository
from services.tour_service import TourService


class BookingService(JsonRepository):

    def __init__(self, file_path: str = "data/bookings.json",
                 tour_service: TourService = None):
        super().__init__(file_path)
        self.tour_service = tour_service or TourService()

    def get_all(self) -> List[Booking]:
        """Returns all bookings."""
        return [Booking.from_dict(d) for d in self._load_all()]

    def get_by_id(self, booking_id: str) -> Optional[Booking]:
        """Returns a booking by ID, or None if not found."""
        for d in self._load_all():
            if d["booking_id"] == booking_id:
                return Booking.from_dict(d)
        return None

    def get_by_customer(self, customer_id: str) -> List[Booking]:
        """Returns all bookings for a specific customer."""
        return [b for b in self.get_all() if b.customer_id == customer_id]

    def get_by_tour(self, tour_id: str) -> List[Booking]:
        """Returns all bookings for a specific tour."""
        return [b for b in self.get_all() if b.tour_id == tour_id]

    def get_by_status(self, status: str) -> List[Booking]:
        """Returns all bookings with a given status."""
        return [b for b in self.get_all() if b.status == status]

    def create(self, customer_id: str, tour_id: str, num_people: int,
                notes: str = "") -> Booking:
        """
        Creates a new booking for a customer on a tour.
        Raises ValueError if tour is unavailable or has insufficient seats.
        """
        tour = self.tour_service.get_by_id(tour_id)
        if not tour:
            raise ValueError(f"Tour '{tour_id}' not found.")
        if not tour.is_available:
            raise ValueError(f"Tour '{tour.title}' has no available seats.")
        if tour.available_seats < num_people:
            raise ValueError(
                f"Not enough seats. Available: {tour.available_seats}, requested: {num_people}."
            )

        total_price = tour.price * num_people
        booking = Booking(
            booking_id=str(uuid.uuid4()),
            customer_id=customer_id,
            tour_id=tour_id,
            num_people=num_people,
            total_price=total_price,
            notes=notes,
        )

        self.tour_service.increment_booked(tour_id, num_people)
        records = self._load_all()
        records.append(booking.to_dict())
        self._save_all(records)
        return booking

    def confirm(self, booking_id: str) -> Booking:
        """Confirms a pending booking."""
        return self._update_status(booking_id, BookingStatus.CONFIRMED)

    def cancel(self, booking_id: str) -> Booking:
        """Cancels a booking and releases the reserved seats."""
        booking = self.get_by_id(booking_id)
        if not booking:
            raise ValueError(f"Booking '{booking_id}' not found.")
        if booking.status == BookingStatus.CANCELLED:
            raise ValueError("Booking is already cancelled.")

        self.tour_service.decrement_booked(booking.tour_id, booking.num_people)
        return self._update_status(booking_id, BookingStatus.CANCELLED)

    def _update_status(self, booking_id: str, status: str) -> Booking:
        """Internal: updates the status field of a booking record."""
        records = self._load_all()
        for i, d in enumerate(records):
            if d["booking_id"] == booking_id:
                d["status"] = status
                records[i] = d
                self._save_all(records)
                return Booking.from_dict(d)
        raise ValueError(f"Booking '{booking_id}' not found.")
