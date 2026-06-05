# Travel Agency Customer Registration System

A Flask web application for managing customers, tours, and bookings.
Built with Python 3, Flask, and JSON file storage using OOP principles.

## Setup & Run

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Seed sample data (run once)
python seed.py

# 3. Start the application
python app.py
```

Then open http://localhost:5000 in your browser.

## Project Structure

```
travel_agency/
├── app.py                      # Flask routes & application entry point
├── seed.py                     # Sample data generator
├── requirements.txt
├── models/
│   ├── customer.py             # Customer entity
│   ├── tour.py                 # Tour entity
│   ├── booking.py              # Booking entity + BookingStatus
│   └── agent.py                # Agent entity
├── services/
│   ├── base_repository.py      # Generic JSON read/write
│   ├── customer_service.py     # Customer CRUD + search
│   ├── tour_service.py         # Tour CRUD + seat management
│   └── booking_service.py      # Booking lifecycle management
├── data/
│   ├── customers.json
│   ├── tours.json
│   └── bookings.json
└── templates/
    ├── base.html
    ├── dashboard.html
    ├── customers.html
    ├── customer_form.html
    ├── customer_detail.html
    ├── tours.html
    ├── tour_form.html
    ├── bookings.html
    └── booking_form.html
```

## Features

- **Customers**: register, view, edit, delete, search, view booking history
- **Tours**: add, edit, delete, search, track seat availability
- **Bookings**: create with seat validation, confirm, cancel, filter by status
- **Dashboard**: live statistics (total customers, tours, bookings, revenue)
