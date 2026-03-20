from datetime import datetime
from decimal import Decimal, InvalidOperation

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required

from app.extensions import db
from app.models import MaintenanceEvent, MaintenancePart, ScheduleItem, Vehicle

main_bp = Blueprint("main", __name__)


def get_vehicle_or_404(vehicle_id):
    vehicle = Vehicle.query.filter_by(id=vehicle_id, user_id=current_user.id).first()
    if vehicle is None:
        abort(404)
    return vehicle


def get_event_or_404(event_id):
    event = (
        MaintenanceEvent.query.join(Vehicle)
        .filter(MaintenanceEvent.id == event_id, Vehicle.user_id == current_user.id)
        .first()
    )
    if event is None:
        abort(404)
    return event


def get_schedule_item_or_404(item_id):
    item = (
        ScheduleItem.query.join(Vehicle)
        .filter(ScheduleItem.id == item_id, Vehicle.user_id == current_user.id)
        .first()
    )
    if item is None:
        abort(404)
    return item


def parse_int(value, default=None):
    if value is None or value == "":
        return default
    try:
        return int(value)
    except ValueError:
        return default


def parse_decimal(value, default=Decimal("0.00")):
    if value is None or value == "":
        return default
    try:
        return Decimal(value)
    except (InvalidOperation, TypeError):
        raise ValueError("Currency values must be valid numbers.")


def parse_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError as exc:
        raise ValueError("Service date must be a valid date.") from exc


def collect_parts(form):
    names = form.getlist("part_name[]")
    manufacturers = form.getlist("part_manufacturer[]")
    numbers = form.getlist("part_number[]")
    quantities = form.getlist("part_quantity[]")
    costs = form.getlist("part_cost[]")
    mileages = form.getlist("part_mileage[]")
    notes = form.getlist("part_notes[]")

    parts = []
    row_count = max(
        len(names),
        len(manufacturers),
        len(numbers),
        len(quantities),
        len(costs),
        len(mileages),
        len(notes),
    )

    for index in range(row_count):
        name = names[index].strip() if index < len(names) else ""
        manufacturer = manufacturers[index].strip() if index < len(manufacturers) else ""
        part_number = numbers[index].strip() if index < len(numbers) else ""
        quantity = parse_int(quantities[index], default=1) if index < len(quantities) else 1
        cost = parse_decimal(costs[index]) if index < len(costs) else Decimal("0.00")
        mileage = parse_int(mileages[index]) if index < len(mileages) else None
        note = notes[index].strip() if index < len(notes) else ""

        if not any([name, manufacturer, part_number, note, cost, mileage]):
            continue

        if not name:
            raise ValueError("Each part row needs at least a part name.")

        parts.append(
            MaintenancePart(
                name=name,
                manufacturer=manufacturer or None,
                part_number=part_number or None,
                quantity=max(quantity or 1, 1),
                cost=cost,
                mileage_at_replacement=mileage,
                notes=note or None,
            )
        )

    return parts


def build_part_rows(form=None, event=None, fallback_mileage=0):
    if form is not None and "part_name[]" in form:
        names = form.getlist("part_name[]")
        manufacturers = form.getlist("part_manufacturer[]")
        numbers = form.getlist("part_number[]")
        quantities = form.getlist("part_quantity[]")
        costs = form.getlist("part_cost[]")
        mileages = form.getlist("part_mileage[]")
        notes = form.getlist("part_notes[]")
        row_count = max(
            len(names),
            len(manufacturers),
            len(numbers),
            len(quantities),
            len(costs),
            len(mileages),
            len(notes),
            1,
        )
        rows = []
        for index in range(row_count):
            rows.append(
                {
                    "name": names[index] if index < len(names) else "",
                    "manufacturer": manufacturers[index] if index < len(manufacturers) else "",
                    "part_number": numbers[index] if index < len(numbers) else "",
                    "quantity": quantities[index] if index < len(quantities) else "1",
                    "cost": costs[index] if index < len(costs) else "0.00",
                    "mileage_at_replacement": mileages[index] if index < len(mileages) else str(fallback_mileage),
                    "notes": notes[index] if index < len(notes) else "",
                }
            )
        return rows

    if event and event.parts:
        return event.parts

    return [None]


def populate_vehicle(vehicle, form):
    nickname = form.get("nickname", "").strip()
    year = parse_int(form.get("year"))
    make = form.get("make", "").strip()
    model = form.get("model", "").strip()
    trim = form.get("trim", "").strip()
    engine = form.get("engine", "").strip()
    drivetrain = form.get("drivetrain", "").strip()
    fuel_type = form.get("fuel_type", "").strip()
    tire_size = form.get("tire_size", "").strip()
    vin = form.get("vin", "").strip()
    current_mileage = parse_int(form.get("current_mileage"), default=0)
    license_plate = form.get("license_plate", "").strip()
    notes = form.get("notes", "").strip()

    if not all([nickname, year, make, model]):
        raise ValueError("Nickname, year, make, and model are required.")
    if year < 1900 or year > 2100:
        raise ValueError("Year must be between 1900 and 2100.")

    vehicle.nickname = nickname
    vehicle.year = year
    vehicle.make = make
    vehicle.model = model
    vehicle.trim = trim or None
    vehicle.engine = engine or None
    vehicle.drivetrain = drivetrain or None
    vehicle.fuel_type = fuel_type or None
    vehicle.tire_size = tire_size or None
    vehicle.vin = vin or None
    vehicle.current_mileage = max(current_mileage or 0, 0)
    vehicle.license_plate = license_plate or None
    vehicle.notes = notes or None


def populate_event(event, form):
    title = form.get("title", "").strip()
    service_date_raw = form.get("service_date", "").strip()
    mileage = parse_int(form.get("mileage"))
    description = form.get("description", "").strip()
    shop_name = form.get("shop_name", "").strip()

    if not all([title, service_date_raw, description]) or mileage is None:
        raise ValueError("Title, service date, mileage, and description are required.")

    event.title = title
    event.service_date = parse_date(service_date_raw)
    event.mileage = max(mileage, 0)
    event.description = description
    event.labor_cost = parse_decimal(form.get("labor_cost"))
    event.shop_name = shop_name or None
    event.parts.clear()

    for part in collect_parts(form):
        if part.mileage_at_replacement is None:
            part.mileage_at_replacement = event.mileage
        event.parts.append(part)

    event.vehicle.current_mileage = max(event.vehicle.current_mileage, event.mileage)


def populate_schedule_item(item, form):
    title = form.get("title", "").strip()
    target_mileage = parse_int(form.get("target_mileage"))
    interval_miles = parse_int(form.get("interval_miles"))
    description = form.get("description", "").strip()
    planned_parts = form.get("planned_parts", "").strip()
    priority = form.get("priority", "routine").strip().lower()

    valid_priorities = {"routine", "recommended", "urgent"}

    if not title or target_mileage is None or not description:
        raise ValueError("Title, target mileage, and description are required.")
    if priority not in valid_priorities:
        raise ValueError("Priority is invalid.")

    item.title = title
    item.target_mileage = max(target_mileage, 0)
    item.interval_miles = max(interval_miles, 0) if interval_miles is not None else None
    item.description = description
    item.planned_parts = planned_parts or None
    item.priority = priority


@main_bp.route("/")
def index():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return render_template("index.html")


@main_bp.route("/health")
def health():
    return {"status": "ok"}, 200


@main_bp.route("/dashboard")
@login_required
def dashboard():
    vehicles = (
        Vehicle.query.filter_by(user_id=current_user.id)
        .order_by(Vehicle.created_at.desc())
        .all()
    )
    due_items = (
        ScheduleItem.query.join(Vehicle)
        .filter(Vehicle.user_id == current_user.id)
        .order_by(ScheduleItem.target_mileage.asc())
        .all()
    )
    due_items = [item for item in due_items if item.is_due_soon][:8]
    return render_template("dashboard.html", vehicles=vehicles, due_items=due_items)


@main_bp.route("/vehicles/new", methods=["GET", "POST"])
@login_required
def create_vehicle():
    if request.method == "POST":
        vehicle = Vehicle(owner=current_user)
        try:
            populate_vehicle(vehicle, request.form)
        except ValueError as exc:
            flash(str(exc), "error")
        else:
            db.session.add(vehicle)
            db.session.commit()
            flash("Vehicle added.", "success")
            return redirect(url_for("main.vehicle_detail", vehicle_id=vehicle.id))

    return render_template("vehicles/form.html", vehicle=None)


@main_bp.route("/vehicles/<int:vehicle_id>")
@login_required
def vehicle_detail(vehicle_id):
    vehicle = get_vehicle_or_404(vehicle_id)
    return render_template("vehicles/detail.html", vehicle=vehicle)


@main_bp.route("/vehicles/<int:vehicle_id>/edit", methods=["GET", "POST"])
@login_required
def edit_vehicle(vehicle_id):
    vehicle = get_vehicle_or_404(vehicle_id)

    if request.method == "POST":
        try:
            populate_vehicle(vehicle, request.form)
        except ValueError as exc:
            flash(str(exc), "error")
        else:
            db.session.commit()
            flash("Vehicle updated.", "success")
            return redirect(url_for("main.vehicle_detail", vehicle_id=vehicle.id))

    return render_template("vehicles/form.html", vehicle=vehicle)


@main_bp.route("/vehicles/<int:vehicle_id>/delete", methods=["POST"])
@login_required
def delete_vehicle(vehicle_id):
    vehicle = get_vehicle_or_404(vehicle_id)
    db.session.delete(vehicle)
    db.session.commit()
    flash("Vehicle deleted.", "success")
    return redirect(url_for("main.dashboard"))


@main_bp.route("/vehicles/<int:vehicle_id>/maintenance/new", methods=["GET", "POST"])
@login_required
def create_maintenance_event(vehicle_id):
    vehicle = get_vehicle_or_404(vehicle_id)
    event = MaintenanceEvent(vehicle=vehicle)

    if request.method == "POST":
        try:
            populate_event(event, request.form)
        except ValueError as exc:
            flash(str(exc), "error")
        else:
            db.session.add(event)
            db.session.commit()
            flash("Maintenance event recorded.", "success")
            return redirect(url_for("main.vehicle_detail", vehicle_id=vehicle.id))

    return render_template(
        "maintenance/form.html",
        vehicle=vehicle,
        event=event,
        today=datetime.today().date(),
        part_rows=build_part_rows(
            form=request.form if request.method == "POST" else None,
            event=event,
            fallback_mileage=vehicle.current_mileage,
        ),
    )


@main_bp.route("/maintenance/<int:event_id>/edit", methods=["GET", "POST"])
@login_required
def edit_maintenance_event(event_id):
    event = get_event_or_404(event_id)

    if request.method == "POST":
        try:
            populate_event(event, request.form)
        except ValueError as exc:
            flash(str(exc), "error")
        else:
            db.session.commit()
            flash("Maintenance event updated.", "success")
            return redirect(url_for("main.vehicle_detail", vehicle_id=event.vehicle.id))

    return render_template(
        "maintenance/form.html",
        vehicle=event.vehicle,
        event=event,
        today=event.service_date,
        part_rows=build_part_rows(
            form=request.form if request.method == "POST" else None,
            event=event,
            fallback_mileage=event.mileage,
        ),
    )


@main_bp.route("/maintenance/<int:event_id>/delete", methods=["POST"])
@login_required
def delete_maintenance_event(event_id):
    event = get_event_or_404(event_id)
    vehicle_id = event.vehicle.id
    db.session.delete(event)
    db.session.commit()
    flash("Maintenance event deleted.", "success")
    return redirect(url_for("main.vehicle_detail", vehicle_id=vehicle_id))


@main_bp.route("/vehicles/<int:vehicle_id>/schedule/new", methods=["GET", "POST"])
@login_required
def create_schedule_item(vehicle_id):
    vehicle = get_vehicle_or_404(vehicle_id)
    item = ScheduleItem(vehicle=vehicle, priority="routine")

    if request.method == "POST":
        try:
            populate_schedule_item(item, request.form)
        except ValueError as exc:
            flash(str(exc), "error")
        else:
            db.session.add(item)
            db.session.commit()
            flash("Schedule item created.", "success")
            return redirect(url_for("main.vehicle_detail", vehicle_id=vehicle.id))

    return render_template("schedule/form.html", vehicle=vehicle, item=item)


@main_bp.route("/schedule/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def edit_schedule_item(item_id):
    item = get_schedule_item_or_404(item_id)

    if request.method == "POST":
        try:
            populate_schedule_item(item, request.form)
        except ValueError as exc:
            flash(str(exc), "error")
        else:
            db.session.commit()
            flash("Schedule item updated.", "success")
            return redirect(url_for("main.vehicle_detail", vehicle_id=item.vehicle.id))

    return render_template("schedule/form.html", vehicle=item.vehicle, item=item)


@main_bp.route("/schedule/<int:item_id>/delete", methods=["POST"])
@login_required
def delete_schedule_item(item_id):
    item = get_schedule_item_or_404(item_id)
    vehicle_id = item.vehicle.id
    db.session.delete(item)
    db.session.commit()
    flash("Schedule item deleted.", "success")
    return redirect(url_for("main.vehicle_detail", vehicle_id=vehicle_id))
