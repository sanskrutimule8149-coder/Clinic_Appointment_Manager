

# Clinic Appointment and Token Manager
# Day 2: Data Dictionary, Input Formats and Validation Rules

## 1. Patient Table

| Field | Data Type | Input Format | Validation Rules |
|---|---|---|---|
| patient_id | INTEGER | Auto-generated number | Must be unique and positive |
| name | TEXT | Alphabetic name | Required, cannot be empty |
| age | INTEGER | Whole number | Must be between 1 and 120 |
| gender | TEXT | Male/Female/Other | Optional, must be a valid choice |
| phone | TEXT | 10-digit number | Required, exactly 10 digits and unique |

## 2. Doctor Table

| Field | Data Type | Input Format | Validation Rules |
|---|---|---|---|
| doctor_id | INTEGER | Auto-generated number | Must be unique and positive |
| name | TEXT | Doctor's name | Required, cannot be empty |
| specialization | TEXT | Text value | Required, cannot be empty |
| phone | TEXT | 10-digit number | Required, exactly 10 digits and unique |

## 3. Appointment Table

| Field | Data Type | Input Format | Validation Rules |
|---|---|---|---|
| appointment_id | INTEGER | Auto-generated number | Must be unique and positive |
| patient_id | INTEGER | Existing patient ID | Required, must exist in Patient table |
| doctor_id | INTEGER | Existing doctor ID | Required, must exist in Doctor table |
| date | TEXT | YYYY-MM-DD | Required, must be a valid date |
| time | TEXT | HH:MM (24-hour format) | Required, must be a valid time |
| status | TEXT | Booked/Completed/Cancelled | Required, must be a valid choice |

## 4. TokenQueue Table

| Field | Data Type | Input Format | Validation Rules |
|---|---|---|---|
| token_id | INTEGER | Auto-generated number | Must be unique and positive |
| appointment_id | INTEGER | Existing appointment ID | Required, must exist in Appointment table |
| token_number | INTEGER | Positive whole number | Required, positive and unique for a doctor on a given date |
| status | TEXT | Waiting/Serving/Completed/Cancelled | Required, must be a valid choice |

## 5. Input Format Rules

1. Names must not be empty.
2. Phone numbers must contain exactly 10 digits.
3. Age must be a whole number between 1 and 120.
4. Date must follow YYYY-MM-DD format.
5. Time must follow 24-hour HH:MM format.
6. IDs must be positive integers and must refer to existing records when used as foreign keys.
7. Status must be selected from the allowed values.
8. Automatically generated IDs must not be entered manually.

## 6. Validation Rules

1. Required fields cannot be left blank.
2. Unique fields must not contain duplicate values.
3. Patient and doctor phone numbers must be unique.
4. Primary keys must be unique.
5. Foreign keys must refer to existing records.
6. Invalid date and time formats must be rejected.
7. Age cannot be negative, zero or greater than 120.
8. A token number cannot be duplicated for the same doctor on the same date.
9. An appointment cannot be created for a non-existing patient or doctor.
10. Invalid inputs should display a clear error message.

## 7. Example Valid Inputs

| Field | Example |
|---|---|
| Patient Name | Rahul Patil |
| Age | 22 |
| Gender | Male |
| Phone | 9876543210 |
| Appointment Date | 2026-12-26 |
| Appointment Time | 10:30 |
| Status | Booked |
| Token Number | 1 |

## 8. Example Invalid Inputs

| Field | Invalid Input | Reason |
|---|---|---|
| Patient Name | Empty | Name is required |
| Age | -5 | Negative age not allowed |
| Phone | 98765 | Must contain 10 digits |
| Date | 26-12-2026 | Wrong date format |
| Time | 25:70 | Invalid time |
| Patient ID | 999 | Patient does not exist |
| Status | Unknown | Invalid status |

## 9. Assumptions

1. Patient and doctor IDs are automatically generated.
2. Phone numbers are stored as TEXT to preserve digits.
3. Dates use YYYY-MM-DD format.
4. Time uses 24-hour format.
5. SQLite will be used for storing records.
6. Validation will be performed before inserting records into the database.
7. Foreign key checking will be enabled in SQLite.
