# Day 4 - Architecture and Design

## Student 1

## Project Architecture

The Clinic Appointment and Token Manager
uses Python and SQLite.

## Architecture Flow

1. User Interface (Menu)
2. Service Layer
3. Repository Layer
4. SQLite Database

## Module Responsibilities

- main.py: Displays the menu and accepts input.
- models.py: Defines the project classes.
- services.py: Handles business rules.
- repository.py: Handles database operations.
- SQLite: Stores project records.

## Data Flow

User → Menu → Service → Repository → SQLite

SQLite → Repository → Service → Menu → User

## Architecture Diagram

```mermaid
flowchart TD
    A[User / Receptionist] --> B[Menu - main.py]
    B --> C[Service - services.py]
    C --> D[Repository - repository.py]
    D --> E[(SQLite Database)]
    C --> F[Models - models.py]
```

## Working of Architecture

1. User selects an option from the menu.
2. Menu sends input to the service layer.
3. Service validates the input.
4. Repository performs database operations.
5. SQLite stores or retrieves the data.
6. Results are displayed to the user.

## Module Interfaces

### main.py
- display_menu()
- get_user_input()

### services.py
- register_patient()
- register_doctor()
- book_appointment()
- cancel_appointment()
- daily_schedule()

### repository.py
- save_patient()
- save_doctor()
- save_appointment()
- get_appointments()

### models.py
- Patient
- Doctor
- Appointment
- TokenQueue

## Design Decision
The menu calls the service layer.
The service layer uses the repository
to access the SQLite database.

## PR Review Checklist

- [ ] Folder structure is correct.
- [ ] Module responsibilities are clear.
- [ ] Function names are agreed upon.
- [ ] Menu connects to the service layer.
- [ ] Service connects to the repository.
- [ ] Repository handles SQLite operations.
- [ ] Tests pass successfully.
- [ ] No real patient data is included.