import json, os, uuid
from datetime import datetime

os.makedirs("data", exist_ok=True)

customers = [
    {"customer_id": str(uuid.uuid4()), "first_name": "Anna",   "last_name": "Kowalski",  "email": "anna@example.com",   "phone": "+371 20000001", "passport_number": "LV1234567", "created_at": datetime.now().isoformat()},
    {"customer_id": str(uuid.uuid4()), "first_name": "Maxim",  "last_name": "Ivanov",    "email": "maxim@example.com",  "phone": "+371 20000002", "passport_number": "RU9876543", "created_at": datetime.now().isoformat()},
    {"customer_id": str(uuid.uuid4()), "first_name": "Olga",   "last_name": "Petrova",   "email": "olga@example.com",   "phone": "+371 20000003", "passport_number": "LV7654321", "created_at": datetime.now().isoformat()},
    {"customer_id": str(uuid.uuid4()), "first_name": "Dmitri", "last_name": "Smirnov",   "email": "dmitri@example.com", "phone": "+371 20000004", "passport_number": "RU1112233", "created_at": datetime.now().isoformat()},
]

tours = [
    {"tour_id": str(uuid.uuid4()), "title": "Greek Island Odyssey",  "destination": "Greece",  "description": "7 days exploring Santorini, Mykonos and Athens.",            "price": 1290.0, "duration_days": 7,  "departure_date": "2025-07-15", "total_seats": 20, "booked_seats": 3,  "created_at": datetime.now().isoformat()},
    {"tour_id": str(uuid.uuid4()), "title": "Barcelona City Break",  "destination": "Spain",   "description": "5 days in Barcelona — Gaudí, tapas, and the beach.",          "price":  890.0, "duration_days": 5,  "departure_date": "2025-08-01", "total_seats": 15, "booked_seats": 0,  "created_at": datetime.now().isoformat()},
    {"tour_id": str(uuid.uuid4()), "title": "Northern Lights Hunt",  "destination": "Norway",  "description": "6 days chasing the aurora in Tromsø and the fjords.",         "price": 1750.0, "duration_days": 6,  "departure_date": "2025-12-10", "total_seats": 10, "booked_seats": 7,  "created_at": datetime.now().isoformat()},
    {"tour_id": str(uuid.uuid4()), "title": "Tuscany Wine & Culture","destination": "Italy",   "description": "8 days touring Florence, Siena and the Chianti wine region.",  "price": 1450.0, "duration_days": 8,  "departure_date": "2025-09-20", "total_seats": 18, "booked_seats": 5,  "created_at": datetime.now().isoformat()},
    {"tour_id": str(uuid.uuid4()), "title": "Prague & Vienna Duo",   "destination": "Czechia", "description": "9 days exploring the historic capitals of Central Europe.",    "price": 1100.0, "duration_days": 9,  "departure_date": "2025-10-05", "total_seats": 25, "booked_seats": 12, "created_at": datetime.now().isoformat()},
]

with open("data/customers.json", "w") as f:
    json.dump(customers, f, indent=2)

with open("data/tours.json", "w") as f:
    json.dump(tours, f, indent=2)

with open("data/bookings.json", "w") as f:
    json.dump([], f, indent=2)

print("✓ Seed data written to data/")
