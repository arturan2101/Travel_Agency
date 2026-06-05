from datetime import datetime


class Customer:

    def __init__(
        self,
        customer_id: str,
        first_name: str,
        last_name: str,
        email: str,
        phone: str,
        passport_number: str,
        created_at: str = None,
    ):
        self.customer_id = customer_id
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone
        self.passport_number = passport_number
        self.created_at = created_at or datetime.now().isoformat()

    @property
    def full_name(self) -> str:
        """Returns full name of the customer."""
        return f"{self.first_name} {self.last_name}"

    def to_dict(self) -> dict:
        """Serializes the customer object to a dictionary for JSON storage."""
        return {
            "customer_id": self.customer_id,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "email": self.email,
            "phone": self.phone,
            "passport_number": self.passport_number,
            "created_at": self.created_at,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Customer":
        """Deserializes a dictionary into a Customer object."""
        return cls(
            customer_id=data["customer_id"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            email=data["email"],
            phone=data["phone"],
            passport_number=data["passport_number"],
            created_at=data.get("created_at"),
        )

    def __repr__(self) -> str:
        return f"Customer(id={self.customer_id}, name={self.full_name}, email={self.email})"
