from datetime import datetime


class BookingStatus:
    PENDING = "pending"
    CONFIRMED = "confirmed"
    CANCELLED = "cancelled"


class Booking:

    def __init__(
        self,
        booking_id: str,
        customer_id: str,
        tour_id: str,
        num_people: int,
        total_price: float,
        status: str = BookingStatus.PENDING,
        notes: str = "",
        created_at: str = None,
    ):
        self.booking_id = booking_id
        self.customer_id = customer_id
        self.tour_id = tour_id
        self.num_people = num_people
        self.total_price = total_price
        self.status = status
        self.notes = notes
        self.created_at = created_at or datetime.now().isoformat()

    def confirm(self):
        """Confirms the booking."""
        self.status = BookingStatus.CONFIRMED

    def cancel(self):
        """Cancels the booking."""
        self.status = BookingStatus.CANCELLED

    def to_dict(self) -> dict:
        """Serializes the Booking object to a dictionary for JSON storage."""
        return {
            "booking_id": self.booking_id,
            "customer_id": self.customer_id,
            "tour_id": self.tour_id,
            "num_people": self.num_people,
            "total_price": self.total_price,
            "status": self.status,
            "notes": self.notes,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Booking":
        """Deserializes a dictionary into a Booking object."""
        return cls(
            booking_id=data["booking_id"],
            customer_id=data["customer_id"],
            tour_id=data["tour_id"],
            num_people=data["num_people"],
            total_price=data["total_price"],
            status=data.get("status", BookingStatus.PENDING),
            notes=data.get("notes", ""),
            created_at=data.get("created_at"),
        )

    def __repr__(self) -> str:
        return f"Booking(id={self.booking_id}, customer={self.customer_id}, tour={self.tour_id}, status={self.status})"
