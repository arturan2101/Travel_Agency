from datetime import datetime


class Tour:

    def __init__(
        self,
        tour_id: str,
        title: str,
        destination: str,
        description: str,
        price: float,
        duration_days: int,
        departure_date: str,
        total_seats: int,
        booked_seats: int = 0,
        created_at: str = None,
    ):
        self.tour_id = tour_id
        self.title = title
        self.destination = destination
        self.description = description
        self.price = price
        self.duration_days = duration_days
        self.departure_date = departure_date
        self.total_seats = total_seats
        self.booked_seats = booked_seats
        self.created_at = created_at or datetime.now().isoformat()

    @property
    def available_seats(self) -> int:
        """Returns number of seats still available."""
        return self.total_seats - self.booked_seats

    @property
    def is_available(self) -> bool:
        """Returns True if tour has available seats."""
        return self.available_seats > 0

    def to_dict(self) -> dict:
        """Serializes the Tour object to a dictionary for JSON storage."""
        return {
            "tour_id": self.tour_id,
            "title": self.title,
            "destination": self.destination,
            "description": self.description,
            "price": self.price,
            "duration_days": self.duration_days,
            "departure_date": self.departure_date,
            "total_seats": self.total_seats,
            "booked_seats": self.booked_seats,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Tour":
        """Deserializes a dictionary into a Tour object."""
        return cls(
            tour_id=data["tour_id"],
            title=data["title"],
            destination=data["destination"],
            description=data["description"],
            price=data["price"],
            duration_days=data["duration_days"],
            departure_date=data["departure_date"],
            total_seats=data["total_seats"],
            booked_seats=data.get("booked_seats", 0),
            created_at=data.get("created_at"),
        )

    def __repr__(self) -> str:
        return f"Tour(id={self.tour_id}, title={self.title}, destination={self.destination})"
