import os

from app import create_app
from app.extensions import db
from app.models import MaintenanceEvent, MaintenancePart, ScheduleItem, User, Vehicle

app = create_app()

# Keep these imports available to the Flask CLI and migration tooling.
__all__ = [
    "app",
    "db",
    "User",
    "Vehicle",
    "MaintenanceEvent",
    "MaintenancePart",
    "ScheduleItem",
]


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=True)
