# Day 3 - Use Cases and Scope

## Student 1

## Project Workflow

1. Patient Registration
2. Appointment Booking
3. Token Generation
4. Daily Schedule

## Main Use Case

Patient registration → Slot booking → Token issue → Daily schedule

## Project Scope

- Register patients and doctors.
- Book appointments.
- Generate token numbers.
- Cancel appointments.
- Search patient records.
- Display daily schedules.
- Prevent double booking.
- Generate basic reports.

## Use Case: Book Appointment

### Actor
- Receptionist

### Precondition
- Patient and doctor must be registered.

### Main Flow
1. Receptionist enters patient ID.
2. Receptionist enters doctor ID.
3. Receptionist enters date and time.
4. System validates the details.
5. System books the appointment.
6. System generates a token number.
7. System displays confirmation.

### Alternative Flow
- If the doctor is already booked, reject the booking.
- If any required field is empty, display an error.

### Postcondition
- Appointment is saved successfully.

## Use Case: Patient Registration

### Actor
- Receptionist

### Main Flow
1. Enter patient ID.
2. Enter patient details.
3. Validate the details.
4. Save patient information.
5. Display registration success.

### Alternative Flow
- Reject duplicate patient ID.
- Display error for empty fields.

## Use Case: Token Generation

### Main Flow
1. Appointment is booked.
2. System generates a token number.
3. System assigns the token to the patient.
4. Display the token number.

## Use Case: Daily Schedule

### Main Flow
1. Enter doctor ID and date.
2. System retrieves appointments.
3. Display appointments in time order.
4. Display patient ID and token number.

### Alternative Flow
- Display "No appointments found" if the schedule is empty.

## In-Scope Features

- Patient registration
- Doctor registration
- Appointment booking
- Appointment cancellation
- Token generation
- Patient search
- Daily schedule
- Basic reports

## Out-of-Scope Features

- Online payment
- Video consultation
- SMS and email notifications
- Online patient portal
- Medical diagnosis

## Project Users

- Receptionist
- Clinic administrator

## Project Goal

To manage clinic appointments and generate
token numbers using Python and SQLite.