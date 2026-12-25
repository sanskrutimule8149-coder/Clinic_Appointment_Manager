
import sqlite3
from src.database import get_connection, initialize_database


class ClinicRepository:

    def __init__(self, db_path="data/clinic.db"):
        self.db_path = db_path
        initialize_database(self.db_path)

    # -------------------------------
    # CREATE PATIENT
    # -------------------------------
    def create_patient(self, patient_id, name, age, gender, phone):

        connection = get_connection(self.db_path)

        try:
            connection.execute("""
                INSERT INTO Patient
                (patient_id, name, age, gender, phone)
                VALUES (?, ?, ?, ?, ?)
            """, (patient_id, name, age, gender, phone))

            connection.commit()
            return True

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Patient ID or phone number already exists, "
                "or patient details are invalid."
            ) from error

        finally:
            connection.close()

    # -------------------------------
    # READ PATIENT
    # -------------------------------
    def get_patient(self, patient_id):

        connection = get_connection(self.db_path)

        try:
            cursor = connection.execute("""
                SELECT patient_id, name, age, gender, phone
                FROM Patient
                WHERE patient_id = ?
            """, (patient_id,))

            result = cursor.fetchone()
            return result

        finally:
            connection.close()

    # -------------------------------
    # CREATE DOCTOR
    # -------------------------------
    def create_doctor(self, doctor_id, name, specialization, phone):

        connection = get_connection(self.db_path)

        try:
            connection.execute("""
                INSERT INTO Doctor
                (doctor_id, name, specialization, phone)
                VALUES (?, ?, ?, ?)
            """, (doctor_id, name, specialization, phone))

            connection.commit()
            return True

        except sqlite3.IntegrityError as error:
            raise ValueError(
                "Doctor ID or phone number already exists, "
                "or doctor details are invalid."
            ) from error

        finally:
            connection.close()

    # -------------------------------
    # READ DOCTOR
    # -------------------------------
    def get_doctor(self, doctor_id):

        connection = get_connection(self.db_path)

        try:
            cursor = connection.execute("""
                SELECT doctor_id, name, specialization, phone
                FROM Doctor
                WHERE doctor_id = ?
            """, (doctor_id,))

            result = cursor.fetchone()
            return result

        finally:
            connection.close()
