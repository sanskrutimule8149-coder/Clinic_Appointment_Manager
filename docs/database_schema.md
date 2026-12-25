
# Clinic Appointment and Token Manager
## Day 4: Database Schema Design

### 1. Patient Table

| Column Name | Data Type | Key | Description |
|---|---|---|---|
| patient_id | INTEGER | Primary Key | Unique patient ID |
| name | TEXT | NOT NULL | Patient name |
| age | INTEGER | NOT NULL | Patient age |
| gender | TEXT | NULL | Patient gender |
| phone | TEXT | UNIQUE, NOT NULL | Patient phone number |

Sample Records:

| patient_id | name | age | gender | phone |
|---|---|---|---|---|
| 1 | Rahul Patil | 22 | Male | 9876543210 |
| 2 | Priya Sharma | 25 | Female | 9876543211 |
| 3 | Amit More | 30 | Male | 9876543212 |

### 2. Doctor Table

| Column Name | Data Type | Key | Description |
|---|---|---|---|
| doctor_id | INTEGER | Primary Key | Unique doctor ID |
| name | TEXT | NOT NULL | Doctor name |
| specialization | TEXT | NOT NULL | Medical specialization |
| phone | TEXT | UNIQUE, NOT NULL | Doctor phone number |

Sample Records:

| doctor_id | name | specialization | phone |
|---|---|---|---|
| 1 | Dr. Amit Joshi | Cardiologist | 9876500001 |
| 2 | Dr. Sneha Patil | Dentist | 9876500002 |
| 3 | Dr. Raj Mehta | General Physician | 9876500003 |

### 3. Appointment Table

| Column Name | Data Type | Key | Description |
|---|---|---|---|
| appointment_id | INTEGER | Primary Key | Unique appointment ID |
| patient_id | INTEGER | Foreign Key | References Patient(patient_id) |
| doctor_id | INTEGER | Foreign Key | References Doctor(doctor_id) |
| date | TEXT | NOT NULL | Appointment date (YYYY-MM-DD) |
| time | TEXT | NOT NULL | Appointment time (HH:MM) |
| status | TEXT | NOT NULL | Appointment status |

Sample Records:

| appointment_id | patient_id | doctor_id | date | time | status |
|---|---|---|---|---|---|
| 1 | 1 | 1 | 2026-12-26 | 10:00 | Booked |
| 2 | 2 | 2 | 2026-12-26 | 11:00 | Booked |
| 3 | 3 | 1 | 2026-12-27 | 12:00 | Booked |

### 4. TokenQueue Table

| Column Name | Data Type | Key | Description |
|---|---|---|---|
| token_id | INTEGER | Primary Key | Unique token ID |
| appointment_id | INTEGER | Foreign Key, UNIQUE | References Appointment(appointment_id) |
| token_number | INTEGER | NOT NULL | Queue token number |
| status | TEXT | NOT NULL | Token status |

Sample Records:

| token_id | appointment_id | token_number | status |
|---|---|---|---|
| 1 | 1 | 1 | Waiting |
| 2 | 2 | 1 | Waiting |
| 3 | 3 | 2 | Waiting |

### 5. Database Relationships

1. Patient and Appointment:
   One patient can have multiple appointments.

2. Doctor and Appointment:
   One doctor can have multiple appointments.

3. Appointment and TokenQueue:
   Each appointment can have one token.

### 6. Database Initialization Decision

Database Name: clinic.db

Database Type: SQLite

Initialization Plan:

1. Use Python's built-in sqlite3 module.
2. Create the database file named clinic.db.
3. Create all four tables when the database is initialized.
4. Use CREATE TABLE IF NOT EXISTS to prevent duplicate table creation.
5. Enable foreign key checking using PRAGMA foreign_keys = ON.
6. Use INTEGER PRIMARY KEY AUTOINCREMENT for automatically generated IDs.
7. Insert sample records only for testing.
8. Keep the database file saved so records remain available after restarting the application.

### 7. Database Design Assumptions

1. Every patient has a unique patient ID.
2. Every doctor has a unique doctor ID.
3. Patient and doctor phone numbers must be unique.
4. An appointment must belong to an existing patient and doctor.
5. Each appointment can have only one token.
6. Token numbers can repeat for different doctors.
7. Token numbers must be unique for the same doctor on the same date.
8. Database records should not be deleted when the application restarts.
