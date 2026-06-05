import os
import sys

# Allow imports from the project root
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask, render_template, request, redirect, url_for, flash, jsonify

from services.customer_service import CustomerService
from services.tour_service import TourService
from services.booking_service import BookingService

app = Flask(__name__)
app.secret_key = "travel-agency-secret-2024"

#Service instances (singletons for this app)
customer_svc = CustomerService("data/customers.json")
tour_svc     = TourService("data/tours.json")
booking_svc  = BookingService("data/bookings.json", tour_service=tour_svc)


# Dashboard
@app.route("/")
def dashboard():
    customers = customer_svc.get_all()
    tours     = tour_svc.get_all()
    bookings  = booking_svc.get_all()
    stats = {
        "total_customers": len(customers),
        "total_tours":     len(tours),
        "total_bookings":  len(bookings),
        "confirmed":       sum(1 for b in bookings if b.status == "confirmed"),
        "pending":         sum(1 for b in bookings if b.status == "pending"),
        "cancelled":       sum(1 for b in bookings if b.status == "cancelled"),
        "revenue":         sum(b.total_price for b in bookings if b.status != "cancelled"),
    }
    return render_template("dashboard.html", stats=stats)


# Customers
@app.route("/customers")
def customers_list():
    query = request.args.get("q", "").strip()
    customers = customer_svc.search(query) if query else customer_svc.get_all()
    return render_template("customers.html", customers=customers, query=query)


@app.route("/customers/new", methods=["GET", "POST"])
def customer_create():
    if request.method == "POST":
        try:
            customer_svc.create(
                first_name=request.form["first_name"].strip(),
                last_name=request.form["last_name"].strip(),
                email=request.form["email"].strip(),
                phone=request.form["phone"].strip(),
                passport_number=request.form["passport_number"].strip(),
            )
            flash("Customer registered successfully.", "success")
            return redirect(url_for("customers_list"))
        except ValueError as e:
            flash(str(e), "error")
    return render_template("customer_form.html", customer=None, action="Create")


@app.route("/customers/<customer_id>/edit", methods=["GET", "POST"])
def customer_edit(customer_id):
    customer = customer_svc.get_by_id(customer_id)
    if not customer:
        flash("Customer not found.", "error")
        return redirect(url_for("customers_list"))
    if request.method == "POST":
        try:
            customer_svc.update(
                customer_id,
                first_name=request.form["first_name"].strip(),
                last_name=request.form["last_name"].strip(),
                email=request.form["email"].strip(),
                phone=request.form["phone"].strip(),
                passport_number=request.form["passport_number"].strip(),
            )
            flash("Customer updated.", "success")
            return redirect(url_for("customers_list"))
        except ValueError as e:
            flash(str(e), "error")
    return render_template("customer_form.html", customer=customer, action="Edit")


@app.route("/customers/<customer_id>/delete", methods=["POST"])
def customer_delete(customer_id):
    customer_svc.delete(customer_id)
    flash("Customer deleted.", "success")
    return redirect(url_for("customers_list"))


@app.route("/customers/<customer_id>")
def customer_detail(customer_id):
    customer = customer_svc.get_by_id(customer_id)
    if not customer:
        flash("Customer not found.", "error")
        return redirect(url_for("customers_list"))
    bookings = booking_svc.get_by_customer(customer_id)
    enriched = []
    for b in bookings:
        tour = tour_svc.get_by_id(b.tour_id)
        enriched.append({"booking": b, "tour": tour})
    return render_template("customer_detail.html", customer=customer, bookings=enriched)


# Tours
@app.route("/tours")
def tours_list():
    query = request.args.get("q", "").strip()
    tours = tour_svc.search(query) if query else tour_svc.get_all()
    return render_template("tours.html", tours=tours, query=query)


@app.route("/tours/new", methods=["GET", "POST"])
def tour_create():
    if request.method == "POST":
        try:
            tour_svc.create(
                title=request.form["title"].strip(),
                destination=request.form["destination"].strip(),
                description=request.form["description"].strip(),
                price=float(request.form["price"]),
                duration_days=int(request.form["duration_days"]),
                departure_date=request.form["departure_date"],
                total_seats=int(request.form["total_seats"]),
            )
            flash("Tour added successfully.", "success")
            return redirect(url_for("tours_list"))
        except (ValueError, KeyError) as e:
            flash(str(e), "error")
    return render_template("tour_form.html", tour=None, action="Add")


@app.route("/tours/<tour_id>/edit", methods=["GET", "POST"])
def tour_edit(tour_id):
    tour = tour_svc.get_by_id(tour_id)
    if not tour:
        flash("Tour not found.", "error")
        return redirect(url_for("tours_list"))
    if request.method == "POST":
        try:
            tour_svc.update(
                tour_id,
                title=request.form["title"].strip(),
                destination=request.form["destination"].strip(),
                description=request.form["description"].strip(),
                price=float(request.form["price"]),
                duration_days=int(request.form["duration_days"]),
                departure_date=request.form["departure_date"],
                total_seats=int(request.form["total_seats"]),
            )
            flash("Tour updated.", "success")
            return redirect(url_for("tours_list"))
        except (ValueError, KeyError) as e:
            flash(str(e), "error")
    return render_template("tour_form.html", tour=tour, action="Edit")


@app.route("/tours/<tour_id>/delete", methods=["POST"])
def tour_delete(tour_id):
    tour_svc.delete(tour_id)
    flash("Tour deleted.", "success")
    return redirect(url_for("tours_list"))


# Bookings
@app.route("/bookings")
def bookings_list():
    status_filter = request.args.get("status", "")
    bookings = booking_svc.get_by_status(status_filter) if status_filter else booking_svc.get_all()
    enriched = []
    for b in bookings:
        customer = customer_svc.get_by_id(b.customer_id)
        tour     = tour_svc.get_by_id(b.tour_id)
        enriched.append({"booking": b, "customer": customer, "tour": tour})
    return render_template("bookings.html", bookings=enriched, status_filter=status_filter)


@app.route("/bookings/new", methods=["GET", "POST"])
def booking_create():
    if request.method == "POST":
        try:
            booking_svc.create(
                customer_id=request.form["customer_id"],
                tour_id=request.form["tour_id"],
                num_people=int(request.form["num_people"]),
                notes=request.form.get("notes", "").strip(),
            )
            flash("Booking created successfully.", "success")
            return redirect(url_for("bookings_list"))
        except ValueError as e:
            flash(str(e), "error")
    customers = customer_svc.get_all()
    tours     = tour_svc.get_available()
    return render_template("booking_form.html", customers=customers, tours=tours)


@app.route("/bookings/<booking_id>/confirm", methods=["POST"])
def booking_confirm(booking_id):
    try:
        booking_svc.confirm(booking_id)
        flash("Booking confirmed.", "success")
    except ValueError as e:
        flash(str(e), "error")
    return redirect(url_for("bookings_list"))


@app.route("/bookings/<booking_id>/cancel", methods=["POST"])
def booking_cancel(booking_id):
    try:
        booking_svc.cancel(booking_id)
        flash("Booking cancelled.", "success")
    except ValueError as e:
        flash(str(e), "error")
    return redirect(url_for("bookings_list"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
