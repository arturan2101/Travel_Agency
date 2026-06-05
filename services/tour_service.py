import uuid
from typing import List, Optional

from models.tour import Tour
from services.base_repository import JsonRepository


class TourService(JsonRepository):

    def __init__(self, file_path: str = "data/tours.json"):
        super().__init__(file_path)

    def get_all(self) -> List[Tour]:
        """Returns all tours."""
        return [Tour.from_dict(d) for d in self._load_all()]

    def get_by_id(self, tour_id: str) -> Optional[Tour]:
        """Returns a tour by ID, or None if not found."""
        for d in self._load_all():
            if d["tour_id"] == tour_id:
                return Tour.from_dict(d)
        return None

    def get_available(self) -> List[Tour]:
        """Returns only tours with available seats."""
        return [t for t in self.get_all() if t.is_available]

    def create(self, title: str, destination: str, description: str,
                price: float, duration_days: int, departure_date: str,
                total_seats: int) -> Tour:
        """Creates and persists a new tour."""
        tour = Tour(
            tour_id=str(uuid.uuid4()),
            title=title,
            destination=destination,
            description=description,
            price=price,
            duration_days=duration_days,
            departure_date=departure_date,
            total_seats=total_seats,
        )
        records = self._load_all()
        records.append(tour.to_dict())
        self._save_all(records)
        return tour

    def update(self, tour_id: str, **kwargs) -> Tour:
        """Updates fields of an existing tour. Raises ValueError if not found."""
        records = self._load_all()
        for i, d in enumerate(records):
            if d["tour_id"] == tour_id:
                for key, value in kwargs.items():
                    if key in d:
                        d[key] = value
                records[i] = d
                self._save_all(records)
                return Tour.from_dict(d)
        raise ValueError(f"Tour with id '{tour_id}' not found.")

    def increment_booked(self, tour_id: str, count: int = 1):
        """Increments the booked_seats count for a tour."""
        records = self._load_all()
        for i, d in enumerate(records):
            if d["tour_id"] == tour_id:
                d["booked_seats"] = d.get("booked_seats", 0) + count
                records[i] = d
                self._save_all(records)
                return
        raise ValueError(f"Tour with id '{tour_id}' not found.")

    def decrement_booked(self, tour_id: str, count: int = 1):
        """Decrements the booked_seats count when a booking is cancelled."""
        records = self._load_all()
        for i, d in enumerate(records):
            if d["tour_id"] == tour_id:
                d["booked_seats"] = max(0, d.get("booked_seats", 0) - count)
                records[i] = d
                self._save_all(records)
                return
        raise ValueError(f"Tour with id '{tour_id}' not found.")

    def delete(self, tour_id: str) -> bool:
        """Deletes a tour by ID. Returns True if deleted."""
        records = self._load_all()
        new_records = [d for d in records if d["tour_id"] != tour_id]
        if len(new_records) == len(records):
            return False
        self._save_all(new_records)
        return True

    def search(self, query: str) -> List[Tour]:
        """Searches tours by title or destination (case-insensitive)."""
        query = query.lower()
        return [t for t in self.get_all()
                if query in t.title.lower() or query in t.destination.lower()]
