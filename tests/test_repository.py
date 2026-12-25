
import tempfile
import unittest
from pathlib import Path

from src.repository import ClinicRepository


class TestClinicRepository(unittest.TestCase):

    def setUp(self):
        # Create a separate temporary database
        self.temp_dir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.temp_dir.name) / "test_clinic.db"

        self.repository = ClinicRepository(self.db_path)

    def tearDown(self):
        self.temp_dir.cleanup()

    # Test patient creation
    def test_create_patient(self):
        result = self.repository.create_patient(
            "P101",
            "Rahul Patil",
            22,
            "Male",
            "9876543210"
        )

        self.assertTrue(result)

    # Test patient retrieval
    def test_read_patient(self):
        self.repository.create_patient(
            "P101",
            "Rahul Patil",
            22,
            "Male",
            "9876543210"
        )

        patient = self.repository.get_patient("P101")

        self.assertEqual(patient[0], "P101")
        self.assertEqual(patient[1], "Rahul Patil")

    # Test duplicate patient ID
    def test_duplicate_patient_id(self):
        self.repository.create_patient(
            "P101",
            "Rahul",
            22,
            "Male",
            "9876543210"
        )

        with self.assertRaises(ValueError):
            self.repository.create_patient(
                "P101",
                "Amit",
                25,
                "Male",
                "9876543211"
            )

    # Test doctor creation
    def test_create_doctor(self):
        result = self.repository.create_doctor(
            "D101",
            "Dr. Amit Joshi",
            "Cardiologist",
            "9876500001"
        )

        self.assertTrue(result)

    # Test doctor retrieval
    def test_read_doctor(self):
        self.repository.create_doctor(
            "D101",
            "Dr. Amit Joshi",
            "Cardiologist",
            "9876500001"
        )

        doctor = self.repository.get_doctor("D101")

        self.assertEqual(doctor[0], "D101")
        self.assertEqual(doctor[1], "Dr. Amit Joshi")

    # Test duplicate doctor ID
    def test_duplicate_doctor_id(self):
        self.repository.create_doctor(
            "D101",
            "Dr. Amit",
            "Cardiologist",
            "9876500001"
        )

        with self.assertRaises(ValueError):
            self.repository.create_doctor(
                "D101",
                "Dr. Raj",
                "Dentist",
                "9876500002"
            )

    # Test missing patient
    def test_missing_patient(self):
        patient = self.repository.get_patient("P999")

        self.assertIsNone(patient)

    # Test missing doctor
    def test_missing_doctor(self):
        doctor = self.repository.get_doctor("D999")

        self.assertIsNone(doctor)


if __name__ == "__main__":
    unittest.main()
