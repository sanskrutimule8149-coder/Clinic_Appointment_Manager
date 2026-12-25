
import sqlite3
from pathlib import Path

# Default database location
DEFAULT_DB_PATH = Path("data/clinic.db")


def get_connection(db_path=DEFAULT_DB_PATH):
    """
    Create and return a SQLite database connection.
    Foreign key checking is enabled for every connection.
    """
    db_path = Path(db_path)

    # Create the parent folder if it does not exist
    db_path.parent.mkdir(parents=True, exist_ok=True)

    connection = sqlite3.connect(db_path)

    # Enable foreign key checking
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


def initialize_database(db_path=DEFAULT_DB_PATH):
    """
    Create all four project tables if they do not already exist.
    """

    connection = get_connection(db_path)

    try:
        connection.executescript("""

        -- 1. Patient Table
        CREATE TABLE IF NOT EXISTS Patient (
            patient_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL CHECK(age BETWEEN 1 AND 120),
            gender TEXT,
            phone TEXT NOT NULL UNIQUE
        );

        -- 2. Doctor Table
        CREATE TABLE IF NOT EXISTS Doctor (
            doctor_id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            specialization TEXT NOT NULL,
            phone TEXT NOT NULL UNIQUE
        );

        -- 3. Appointment Table
        CREATE TABLE IF NOT EXISTS Appointment (
            appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id TEXT NOT NULL,
            doctor_id TEXT NOT NULL,
            date TEXT NOT NULL,
            time TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Booked'
                CHECK(status IN ('Booked', 'Completed', 'Cancelled')),

            FOREIGN KEY (patient_id)
                REFERENCES Patient(patient_id),

            FOREIGN KEY (doctor_id)
                REFERENCES Doctor(doctor_id)
        );

        -- Prevent two active appointments in the same doctor slot
        CREATE UNIQUE INDEX IF NOT EXISTS
        unique_doctor_appointment_slot
        ON Appointment(doctor_id, date, time)
        WHERE status NOT IN ('Cancelled', 'Completed');

        -- 4. TokenQueue Table
        CREATE TABLE IF NOT EXISTS TokenQueue (
            token_id INTEGER PRIMARY KEY AUTOINCREMENT,
            appointment_id INTEGER NOT NULL UNIQUE,
            token_number INTEGER NOT NULL CHECK(token_number > 0),
            status TEXT NOT NULL DEFAULT 'Waiting'
                CHECK(status IN ('Waiting', 'Serving', 'Completed', 'Cancelled')),

            FOREIGN KEY (appointment_id)
                REFERENCES Appointment(appointment_id)
        );

        """)

        connection.commit()
        print("Database initialized successfully!")

    except sqlite3.Error:
        connection.rollback()
        raise

    finally:
        connection.close()


# Run initialization when this file is executed directly
if __name__ == "__main__":
    initialize_database()
