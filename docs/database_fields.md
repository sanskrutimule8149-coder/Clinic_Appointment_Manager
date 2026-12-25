
# Clinic Appointment and Token Manager
## Database Field Design

### 1. Patient Table

| Field Name | Data Type | Required | Unique | Description |
|---|---|---|---|---|
| patient_id | INTEGER | Yes | Yes (Primary Key) | Unique patient ID |
| name | TEXT | Yes | No | Patient name |
| age | INTEGER | Yes | No | Patient age |
| gender | TEXT | No | No | Patient gender |
| phone | TEXT | Yes | Yes | Patient contact number |

### 2. Doctor Table

| Field Name | Data Type | Required | Unique | Description |
|---|---|---|---|---|
| doctor_id | INTEGER | Yes | Yes (Primary Key) | Unique doctor ID |
| name | TEXT | Yes | No | Doctor name |
| specialization | TEXT | Yes | No | Doctor specialization |
| phone | TEXT | Yes | Yes | Doctor contact number |

### 3. Appointment Table

| Field Name | Data Type | Required | Unique | Description |
|---|---|---|---|---|
| appointment_id | INTEGER | Yes | Yes (Primary Key) | Unique appointment ID |
| patient_id | INTEGER | Yes | No | Patient ID (Foreign Key) |
| doctor_id | INTEGER | Yes | No | Doctor ID (Foreign Key) |
| date | TEXT | Yes | No | Appointment date |
| time | TEXT | Yes | No | Appointment time |
| status | TEXT | Yes | No | Appointment status |

### 4. TokenQueue Table

| Field Name | Data Type | Required | Unique | Description |
|---|---|---|---|---|
| token_id | INTEGER | Yes | Yes (Primary Key) | Unique token ID |
| appointment_id | INTEGER | Yes | Yes (Foreign Key) | Related appointment |
| token_number | INTEGER | Yes | No | Patient queue number |
| status | TEXT | Yes | No | Token status |

## Relationships

1. One patient can have many appointments.
2. One doctor can have many appointments.
3. Each appointment belongs to one patient and one doctor.
4. Each token belongs to an appointment.
5. Patient ID and Doctor ID are foreign keys in the Appointment table.
6. Appointment ID is a foreign key in the TokenQueue table.

## Important Assumptions

1. Every patient has a unique patient ID.
2. Every doctor has a unique doctor ID.
3. Patient phone numbers and doctor phone numbers must be unique.
4. Appointment date and time are required.
5. A patient can book multiple appointments.
6. A doctor can attend multiple appointments.
7. A token number should be unique for a particular doctor and appointment date.
8. An appointment must belong to an existing patient and doctor.
