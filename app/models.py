from datetime import date

from flask_login import UserMixin
from werkzeug.security import check_password_hash, generate_password_hash

from app.extensions import db, login_manager


@login_manager.user_loader
def load_user(user_id):
    return db.session.get(User, int(user_id))


class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    name = db.Column(db.String(120), nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    created_at = db.Column(db.DateTime, server_default=db.func.now(), nullable=False)

    vehicles = db.relationship("Vehicle", back_populates="owner", cascade="all, delete-orphan")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)


class Vehicle(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    nickname = db.Column(db.String(120), nullable=False)
    year = db.Column(db.Integer, nullable=False)
    make = db.Column(db.String(120), nullable=False)
    model = db.Column(db.String(120), nullable=False)
    trim = db.Column(db.String(120))
    engine = db.Column(db.String(120))
    drivetrain = db.Column(db.String(120))
    fuel_type = db.Column(db.String(80))
    tire_size = db.Column(db.String(80))
    vin = db.Column(db.String(32))
    current_mileage = db.Column(db.Integer, nullable=False, default=0)
    license_plate = db.Column(db.String(32))
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, server_default=db.func.now(), nullable=False)

    owner = db.relationship("User", back_populates="vehicles")
    maintenance_events = db.relationship(
        "MaintenanceEvent",
        back_populates="vehicle",
        cascade="all, delete-orphan",
        order_by="desc(MaintenanceEvent.service_date)",
    )
    schedule_items = db.relationship(
        "ScheduleItem",
        back_populates="vehicle",
        cascade="all, delete-orphan",
        order_by="ScheduleItem.target_mileage",
    )

    @property
    def display_name(self):
        return f"{self.year} {self.make} {self.model}"

    @property
    def upcoming_schedule_count(self):
        return sum(1 for item in self.schedule_items if item.is_due_soon)


class MaintenanceEvent(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    vehicle_id = db.Column(db.Integer, db.ForeignKey("vehicle.id"), nullable=False)
    title = db.Column(db.String(160), nullable=False)
    service_date = db.Column(db.Date, nullable=False, default=date.today)
    mileage = db.Column(db.Integer, nullable=False)
    description = db.Column(db.Text, nullable=False)
    labor_cost = db.Column(db.Numeric(10, 2), default=0)
    shop_name = db.Column(db.String(160))
    created_at = db.Column(db.DateTime, server_default=db.func.now(), nullable=False)

    vehicle = db.relationship("Vehicle", back_populates="maintenance_events")
    parts = db.relationship(
        "MaintenancePart",
        back_populates="event",
        cascade="all, delete-orphan",
        order_by="MaintenancePart.id",
    )

    @property
    def total_cost(self):
        part_cost = sum(float(part.cost or 0) for part in self.parts)
        return part_cost + float(self.labor_cost or 0)


class MaintenancePart(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey("maintenance_event.id"), nullable=False)
    name = db.Column(db.String(160), nullable=False)
    manufacturer = db.Column(db.String(160))
    part_number = db.Column(db.String(120))
    quantity = db.Column(db.Integer, nullable=False, default=1)
    cost = db.Column(db.Numeric(10, 2), default=0)
    mileage_at_replacement = db.Column(db.Integer)
    notes = db.Column(db.Text)

    event = db.relationship("MaintenanceEvent", back_populates="parts")


class ScheduleItem(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    vehicle_id = db.Column(db.Integer, db.ForeignKey("vehicle.id"), nullable=False)
    title = db.Column(db.String(160), nullable=False)
    target_mileage = db.Column(db.Integer, nullable=False)
    interval_miles = db.Column(db.Integer)
    description = db.Column(db.Text, nullable=False)
    planned_parts = db.Column(db.Text)
    priority = db.Column(db.String(32), nullable=False, default="routine")
    created_at = db.Column(db.DateTime, server_default=db.func.now(), nullable=False)

    vehicle = db.relationship("Vehicle", back_populates="schedule_items")

    @property
    def mileage_delta(self):
        return self.target_mileage - self.vehicle.current_mileage

    @property
    def is_due(self):
        return self.mileage_delta <= 0

    @property
    def is_due_soon(self):
        return self.mileage_delta <= 1000
