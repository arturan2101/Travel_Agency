import uuid
from typing import List, Optional

from models.customer import Customer
from services.base_repository import JsonRepository


class CustomerService(JsonRepository):

    def __init__(self, file_path: str = "data/customers.json"):
        super().__init__(file_path)

    def get_all(self) -> List[Customer]:
        """Returns all customers."""
        return [Customer.from_dict(d) for d in self._load_all()]

    def get_by_id(self, customer_id: str) -> Optional[Customer]:
        """Returns a customer by ID, or None if not found."""
        for d in self._load_all():
            if d["customer_id"] == customer_id:
                return Customer.from_dict(d)
        return None

    def get_by_email(self, email: str) -> Optional[Customer]:
        """Returns a customer by email, or None if not found."""
        for d in self._load_all():
            if d["email"].lower() == email.lower():
                return Customer.from_dict(d)
        return None

    def create(self, first_name: str, last_name: str, email: str,
                phone: str, passport_number: str) -> Customer:
        """Creates and persists a new customer. Raises ValueError if email already exists."""
        if self.get_by_email(email):
            raise ValueError(f"Customer with email '{email}' already exists.")

        customer = Customer(
            customer_id=str(uuid.uuid4()),
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone,
            passport_number=passport_number,
        )
        records = self._load_all()
        records.append(customer.to_dict())
        self._save_all(records)
        return customer

    def update(self, customer_id: str, **kwargs) -> Customer:
        """Updates fields of an existing customer. Raises ValueError if not found."""
        records = self._load_all()
        for i, d in enumerate(records):
            if d["customer_id"] == customer_id:
                for key, value in kwargs.items():
                    if key in d:
                        d[key] = value
                records[i] = d
                self._save_all(records)
                return Customer.from_dict(d)
        raise ValueError(f"Customer with id '{customer_id}' not found.")

    def delete(self, customer_id: str) -> bool:
        """Deletes a customer by ID. Returns True if deleted, False if not found."""
        records = self._load_all()
        new_records = [d for d in records if d["customer_id"] != customer_id]
        if len(new_records) == len(records):
            return False
        self._save_all(new_records)
        return True

    def search(self, query: str) -> List[Customer]:
        """Searches customers by name, email, or phone (case-insensitive)."""
        query = query.lower()
        results = []
        for customer in self.get_all():
            if (query in customer.first_name.lower()
                    or query in customer.last_name.lower()
                    or query in customer.email.lower()
                    or query in customer.phone):
                results.append(customer)
        return results
