# Student 1 – Day 2
## Requirements

### User Stories and Acceptance Criteria

Project: Clinic Appointment and Token Manager
### User Story 1: Book Appointment
As a receptionist, I want to book an appointment
so that patients can visit the doctor.

Acceptance Criteria:
- Patient details must be entered.
- Appointment date and time must be selected.
- Appointment must be saved successfully.

### User Story 2: Cancel Appointment
As a receptionist, I want to cancel an appointment
so that the time slot becomes available.

Acceptance Criteria:
- Appointment must exist.
- Appointment status must change to Cancelled.
### User Story 3: Issue Token
As a receptionist, I want to issue a token to a patient
so that the patient can wait for their turn.

Acceptance Criteria:
- The patient must have a valid appointment.
- Each patient must receive a unique token number.
- The token number must be saved successfully.

### User Story 4: View Daily Schedule
As a doctor, I want to view my daily appointment schedule
so that I can manage my patients.

Acceptance Criteria:
- The doctor must be able to select a date.
- All appointments for that date must be displayed.
- Patient name and appointment time must be visible.
### User Story 5: Prevent Double Booking
As a receptionist, I want to check slot availability
so that two patients are not booked with the same
doctor at the same time.

Acceptance Criteria:
- The system must check the selected doctor's slot.
- If the slot is already booked, booking must be blocked.
- The system must display a slot unavailable message.

### User Story 6: View Daily Report
As an administrator, I want to view a daily report
so that I can track clinic activity.

Acceptance Criteria:
- The administrator must be able to select a date.
- The report must show the total appointments.
- The report must show the total tokens issued.
### User Story 7: Register Patient
As a receptionist, I want to register a new patient
so that their details can be stored in the system.

Acceptance Criteria:
- Patient name, age and phone number must be entered.
- Required fields must not be empty.
- Patient details must be saved successfully.

### User Story 8: Search Patient
As a receptionist, I want to search for a patient
so that I can quickly find their details.

Acceptance Criteria:
- The receptionist must be able to search by patient ID.
- Matching patient details must be displayed.
- If no patient is found, a message must be displayed.
### User Story 9: Update Appointment
As a receptionist, I want to update an appointment
so that I can change the patient's booking.

Acceptance Criteria:
- The appointment must exist.
- The new time slot must be available.
- The updated details must be saved successfully.

### User Story 10: Check Token Status
As a receptionist, I want to check the token status
so that I can manage the patient queue.

Acceptance Criteria:
- The system must display the token number.
- Token status must be Waiting, In Progress or Completed.
- The updated status must be saved successfully.
## Functional Requirements

1. The system shall allow patient registration.
2. The system shall allow patient searching.
3. The system shall allow appointment booking.
4. The system shall allow appointment cancellation.
5. The system shall allow appointment updates.
6. The system shall generate unique tokens.
7. The system shall prevent double booking.
8. The system shall display the daily schedule.
9. The system shall maintain token status.
10. The system shall generate daily reports.
## Non-Functional Requirements

1. The system should be easy to use.
2. The system should respond quickly.
3. The system should store data accurately.
4. The system should protect patient information.
5. The system should be reliable.
6. The system should be easy to maintain.
7. The system should display clear error messages.
8. The system should work on Windows.
## Validation Rules

1. Patient name must not be empty.
2. Patient age must be a valid positive number.
3. Phone number must contain 10 digits.
4. Appointment date must not be in the past.
5. Appointment time must be available.
6. Duplicate appointments must not be allowed.
7. Each token number must be unique.
8. Invalid input must display an error message.
## Data Requirements

### Patient Table
- Patient ID
- Patient Name
- Age
- Phone Number

### Doctor Table
- Doctor ID
- Doctor Name
- Specialization

### Appointment Table
- Appointment ID
- Patient ID
- Doctor ID
- Appointment Date
- Appointment Time
- Appointment Status

### Token Table
- Token ID
- Appointment ID
- Token Number
- Token Status
## System Workflow

1. Start the system.
2. Register or search for a patient.
3. Select a doctor.
4. Select the appointment date and time.
5. Check slot availability.
6. Book the appointment.
7. Generate a token.
8. Update the token status.
9. View the daily schedule.
10. Generate the daily report.
11. Exit the system.
## Day 2 Completion Checklist

- [x] 10 user stories defined
- [x] Acceptance criteria written
- [x] Functional requirements defined
- [x] Non-functional requirements defined
- [x] Validation rules defined
- [x] Database fields identified
- [x] System workflow defined