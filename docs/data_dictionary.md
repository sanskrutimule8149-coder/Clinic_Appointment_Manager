
# Clinic Appointment and Token Manager
# Day 2 - Data Dictionary, Input Formats and Validation Rules

## 1. Patient Table

| Field Name | Data Type | Input Format | Validation Rules |
|---|---|---|---|
| patient_id | INTEGER | Auto-generated number | Must be unique and primary key |
| name | TEXT | Example: Rahul Patil | Required, cannot be empty |
| age | INTEGER | Example: 25 | Required, must be between 1 and 120 |
| gender | TEXT | Male/Female/Other | Optional, must contain a valid value |
| phone | TEXT | 10-digit mobile number | Required, exactly 10 digits, unique |

## 2. Doctor Table

| Field Name | Data Type | Input Format | Validation Rules |
|---|---|---|---|
| doctor_id | INTEGER | Auto-generated number | Must be unique and primary key |
| name | TEXT | Example: Dr. Amit Shah | Required, cannot be empty |
| specialization | TEXT | Example: Cardiologist | Required, cannot be empty |
| phone | TEXT | 10-digit mobile number | Required, exactly 10 digits, unique |

## 3. Appointment Table

| Field Name | Data Type | Input Format | Validation Rules |
|---|---|---|---|
| appointment_id | INTEGER | Auto-generated number | Must be unique and primary key |
| patient_id | INTEGER | Existing patient ID | Required, must exist in Patient table |
| doctor_id | INTEGER | Existing doctor ID | Required, must exist in Doctor table |
| date | TEXT | YYYY-MM-DD | Required, must be a valid date |
| time | TEXT | HH:MM (24-hour format) | Required, valid time format |
| status | TEXT | Booked/Completed/Cancelled | Required, must be a valid status |

## 4. TokenQueue Table

| Field Name | Data Type | Input Format | Validation Rules |
|---|---|---|---|
| token_id | INTEGER | Auto-generated number | Must be unique and primary key |
| appointment_id | INTEGER | Existing appointment ID | Required, must exist in Appointment table |
| token_number | INTEGER | Example: 1, 2, 3 | Required, positive number |
| status | TEXT | Waiting/Serving/Completed/Cancelled | Required, must be a valid status |

## 5. General Input Validation Rules

1. Required fields cannot be empty.
2. Phone numbers must contain exactly 10 digits.
3. Age must be between 1 and 120.
4. Date must follow YYYY-MM-DD format.
5. Time must follow 24-hour HH:MM format.
6. Primary key values must be unique.
7. Foreign key values must refer to existing records.
8. Duplicate phone numbers are not allowed.
9. Appointment status must be Booked, Completed or Cancelled.
10. Token numbers must be positive integers.

## 6. Example Valid Inputs

### Patient
- Name: Rahul Patil
- Age: 25
- Gender: Male
- Phone: 9876543210

### Doctor
- Name: Dr. Amit Shah
- Specialization: Cardiologist
- Phone: 9876543211

### Appointment
- Patient ID: 1
- Doctor ID: 1
- Date: 2026-12-26
- Time: 10:30
- Status: Booked

### TokenQueue
- Appointment ID: 1
- Token Number: 1
- Status: Waiting

## 7. Invalid Input Examples

| Input | Reason |
|---|---|
| Age: -5 | Age cannot be negative |
| Phone: 12345 | Must contain 10 digits |
| Date: 26-12-2026 | Wrong date format |
| Time: 25:90 | Invalid time |
| Name: Empty | Name is required |
| Patient ID: 99 | Patient must exist |
| Token Number: 0 | Must be positive |

## 8. Assumptions

1. IDs are generated automatically by SQLite.
2. Phone numbers are stored as TEXT to preserve leading zeros.
3. Date format is YYYY-MM-DD.
4. Time format is 24-hour HH:MM.
5. Validation is performed before saving records.
6. SQLite constraints are also used to prevent invalid and duplicate data.
