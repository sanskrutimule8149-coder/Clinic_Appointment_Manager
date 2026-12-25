
import sqlite3
import tempfile
import unittest
from pathlib import Path

from src.database import initialize_database, get_connection


class TestDatabaseInitialization(unittest.TestCase):

    def setUp(self):
        # Create a temporary folder for testing
        self.temp_dir = tempfile.TemporaryDirectory()

        # Use a separate test database
        self.db_path = Path(self.temp_dir.name) / "test_clinic.db"

        # Initialize the test database
        initialize_database(self.db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_database_tables_created(self):
        connection = get_connection(self.db_path)

        cursor = connection.execute("""
            SELECT name FROM sqlite_master
            WHERE type = 'table'
        """)

        tables = {row[0] for row in cursor.fetchall()}

        connection.close()

        self.assertTrue({
            "Patient",
            "Doctor",
            "Appointment",
            "TokenQueue"
        }.issubset(tables))

    def test_foreign_keys_enabled(self):
        connection = get_connection(self.db_path)

        result = connection.execute(
            "PRAGMA foreign_keys"
        ).fetchone()[0]

        connection.close()

        self.assertEqual(result, 1)

    def test_duplicate_patient_id_rejected(self):
        connection = get_connection(self.db_path)

        connection.execute("""
            INSERT INTO Patient
            (patient_id, name, age, gender, phone)
            VALUES (?, ?, ?, ?, ?)
        """, ("P101", "Rahul", 22, "Male", "9876543210"))

        with self.assertRaises(sqlite3.IntegrityError):
            connection.execute("""
                INSERT INTO Patient
                (patient_id, name, age, gender, phone)
                VALUES (?, ?, ?, ?, ?)
            """, ("P101", "Amit", 25, "Male", "9876543211"))

        connection.close()

    def test_missing_patient_foreign_key_rejected(self):
        connection = get_connection(self.db_path)

        with self.assertRaises(sqlite3.IntegrityError):
            connection.execute("""
                INSERT INTO Appointment
                (patient_id, doctor_id, date, time)
                VALUES (?, ?, ?, ?)
            """, ("UNKNOWN", "D101", "2026-01-05", "10:00"))

        connection.close()

    def test_valid_records_can_be_inserted(self):
        connection = get_connection(self.db_path)

        connection.execute("""
            INSERT INTO Patient
            VALUES (?, ?, ?, ?, ?)
        """, ("P101", "Rahul", 22, "Male", "9876543210"))

        connection.execute("""
            INSERT INTO Doctor
            VALUES (?, ?, ?, ?)
        """, ("D101", "Dr. Amit", "Cardiologist", "9876500001"))

        connection.execute("""
            INSERT INTO Appointment
            (patient_id, doctor_id, date, time)
            VALUES (?, ?, ?, ?)
        """, ("P101", "D101", "2026-01-05", "10:00"))

        connection.commit()

        result = connection.execute("""
            SELECT patient_id, doctor_id
            FROM Appointment
        """).fetchone()

        connection.close()

        self.assertEqual(result, ("P101", "D101"))


if __name__ == "__main__":
    unittest.main()
