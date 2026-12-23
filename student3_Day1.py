
import sqlite3

# Connect to database
conn = sqlite3.connect("hospital.db")
conn.execute("PRAGMA foreign_keys = ON")
cursor = conn.cursor()

# Patient Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Patient (
    patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    gender TEXT NOT NULL,
    phone TEXT NOT NULL UNIQUE,
    address TEXT
)
""")

# Doctor Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Doctor (
    doctor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    specialization TEXT NOT NULL,
    phone TEXT NOT NULL UNIQUE,
    email TEXT UNIQUE
)
""")

# Appointment Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS Appointment (
    appointment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_id INTEGER NOT NULL,
    doctor_id INTEGER NOT NULL,
    date TEXT NOT NULL,
    time TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Scheduled',
    FOREIGN KEY (patient_id) REFERENCES Patient(patient_id),
    FOREIGN KEY (doctor_id) REFERENCES Doctor(doctor_id),
    UNIQUE (doctor_id, date, time)
)
""")

# TokenQueue Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS TokenQueue (
    token_id INTEGER PRIMARY KEY AUTOINCREMENT,
    appointment_id INTEGER NOT NULL UNIQUE,
    token_number INTEGER NOT NULL,
    queue_status TEXT NOT NULL DEFAULT 'Waiting',
    FOREIGN KEY (appointment_id)
        REFERENCES Appointment(appointment_id)
)
""")

conn.commit()
conn.close()

print("Day 1 database schema created successfully!")
