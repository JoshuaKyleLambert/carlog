import unittest

from app import create_app
from app.extensions import db
from app.models import MaintenanceEvent, ScheduleItem, Vehicle


class CarLogAppTestCase(unittest.TestCase):
    def setUp(self):
        self.app = create_app(
            {
                "TESTING": True,
                "SECRET_KEY": "test-secret",
                "SQLALCHEMY_DATABASE_URI": "sqlite:///:memory:",
            }
        )
        self.client = self.app.test_client()
        with self.app.app_context():
            db.drop_all()
            db.create_all()

    def tearDown(self):
        with self.app.app_context():
            db.session.remove()
            db.drop_all()

    def register_and_login(self):
        response = self.client.post(
            "/register",
            data={
                "name": "Josh",
                "email": "josh@example.com",
                "password": "password123",
                "confirm_password": "password123",
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Account created.", response.data)

    def create_vehicle(self):
        response = self.client.post(
            "/vehicles/new",
            data={
                "nickname": "Daily Driver",
                "year": "2020",
                "make": "Toyota",
                "model": "Tacoma",
                "trim": "TRD Off-Road",
                "engine": "3.5L V6",
                "drivetrain": "4WD",
                "fuel_type": "Gasoline",
                "tire_size": "265/70R16",
                "current_mileage": "45000",
                "vin": "1ABCDEFGH23456789",
                "license_plate": "ABC123",
                "notes": "Primary truck",
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Vehicle added.", response.data)
        with self.app.app_context():
            return Vehicle.query.one().id

    def test_vehicle_event_schedule_edit_and_delete_flows(self):
        self.register_and_login()
        vehicle_id = self.create_vehicle()

        response = self.client.post(
            f"/vehicles/{vehicle_id}/maintenance/new",
            data={
                "title": "Brake Service",
                "service_date": "2026-03-19",
                "mileage": "46000",
                "labor_cost": "125.50",
                "shop_name": "Garage 7",
                "description": "Replaced front pads and rotors.",
                "part_name[]": ["Front Pads", "Front Rotors"],
                "part_manufacturer[]": ["Akebono", "Brembo"],
                "part_number[]": ["ACT123", "09.A123.11"],
                "part_quantity[]": ["1", "2"],
                "part_cost[]": ["89.99", "160.00"],
                "part_mileage[]": ["46000", "46000"],
                "part_notes[]": ["Ceramic pad set", "Coated rotor pair"],
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Maintenance event recorded.", response.data)

        response = self.client.post(
            f"/vehicles/{vehicle_id}/schedule/new",
            data={
                "title": "60k Service",
                "target_mileage": "60000",
                "interval_miles": "15000",
                "priority": "recommended",
                "description": "Inspect plugs and change fluids.",
                "planned_parts": "Spark plugs, transmission fluid, filters",
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Schedule item created.", response.data)

        with self.app.app_context():
            event_id = MaintenanceEvent.query.one().id
            item_id = ScheduleItem.query.one().id

        response = self.client.post(
            f"/maintenance/{event_id}/edit",
            data={
                "title": "Brake Service Refresh",
                "service_date": "2026-03-20",
                "mileage": "46250",
                "labor_cost": "140.00",
                "shop_name": "Garage 7",
                "description": "Adjusted bedding and replaced hardware.",
                "part_name[]": ["Hardware Kit"],
                "part_manufacturer[]": ["Akebono"],
                "part_number[]": ["HK-55"],
                "part_quantity[]": ["1"],
                "part_cost[]": ["22.50"],
                "part_mileage[]": ["46250"],
                "part_notes[]": ["Slider hardware"],
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Maintenance event updated.", response.data)
        self.assertIn(b"Brake Service Refresh", response.data)
        self.assertIn(b"Hardware Kit", response.data)

        response = self.client.post(
            f"/schedule/{item_id}/edit",
            data={
                "title": "60k Major Service",
                "target_mileage": "61000",
                "interval_miles": "15000",
                "priority": "urgent",
                "description": "Advance the milestone for a long trip.",
                "planned_parts": "Plugs, coolant, belt kit",
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Schedule item updated.", response.data)
        self.assertIn(b"60k Major Service", response.data)

        response = self.client.post(
            f"/vehicles/{vehicle_id}/edit",
            data={
                "nickname": "Overland Truck",
                "year": "2021",
                "make": "Toyota",
                "model": "Tacoma",
                "trim": "TRD Off-Road",
                "engine": "3.5L V6",
                "drivetrain": "4WD",
                "fuel_type": "Gasoline",
                "tire_size": "285/70R17",
                "current_mileage": "47000",
                "vin": "1ABCDEFGH23456789",
                "license_plate": "ABC123",
                "notes": "Updated profile",
            },
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Vehicle updated.", response.data)
        self.assertIn(b"Overland Truck", response.data)
        self.assertIn(b"285/70R17", response.data)

        response = self.client.post(
            f"/schedule/{item_id}/delete",
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Schedule item deleted.", response.data)

        response = self.client.post(
            f"/maintenance/{event_id}/delete",
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Maintenance event deleted.", response.data)

        response = self.client.post(
            f"/vehicles/{vehicle_id}/delete",
            follow_redirects=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Vehicle deleted.", response.data)


if __name__ == "__main__":
    unittest.main()
