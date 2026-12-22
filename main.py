patients = []

def register_patient():
    patient_id = len(patients) + 1
    name = input("Enter Patient Name: ")
    age = input("Enter Patient Age: ")
    phone = input("Enter Phone Number: ")

    patient = {
        "id": patient_id,
        "name": name,
        "age": age,
        "phone": phone
    }

    patients.append(patient)

    print("Patient Registered Successfully!")
def main():
    while True:
        print("\n--- Clinic Appointment Manager ---")
        print("1. Register Patient")
        print("2. Add Doctor")
        print("3. Book Appointment")
        print("4. Generate Token")
        print("5. View Appointments")
        print("6. Search Patient")
        print("7. Cancel Appointment")
        print("8. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_patient()

        elif choice == "2":
            print("Add Doctor")

        elif choice == "3":
            print("Book Appointment")

        elif choice == "4":
            print("Generate Token")

        elif choice == "5":
            print("View Appointments")

        elif choice == "6":
            print("Search Patient")

        elif choice == "7":
            print("Cancel Appointment")

        elif choice == "8":
            print("Thank you!")
            break

        else:
            print("Invalid Choice")


main()