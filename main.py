# Online Python compiler (interpreter)
# Write and run Python online using this editor.

# Hospital Management System 

patients = []

def add_patient():
    patient_id = input("Enter Patient ID: ")
    name = input("Enter Patient Name: ")
    age = input("Enter Age: ")
    disease = input("Enter Disease: ")

    patient = {
        "ID": patient_id,
        "Name": name,
        "Age": age,
        "Disease": disease
    }

    patients.append(patient)
    print("Patient added successfully!\n")


def view_patients():
    if len(patients) == 0:
        print("No patient records found.\n")
    else:
        print("\n--- Patient Records ---")
        for patient in patients:
            print("ID:", patient["ID"])
            print("Name:", patient["Name"])
            print("Age:", patient["Age"])
            print("Disease:", patient["Disease"])
            print("------------------------")

def search_patient():
    patient_id = input("Enter Patient ID to search: ")

    for patient in patients:
        if patient["ID"] == patient_id:
            print("\nPatient Found")
            print("ID:", patient["ID"])
            print("Name:", patient["Name"])
            print("Age:", patient["Age"])
            print("Disease:", patient["Disease"])
            return

    print("Patient not found.\n")


def delete_patient():
    patient_id = input("Enter Patient ID to delete: ")

    for patient in patients:
        if patient["ID"] == patient_id:
            patients.remove(patient)
            print("Patient deleted successfully.\n")
            return

    print("Patient not found.\n")

def menu():
    while True:
        print("===== Hospital Management System =====")
        print("1. Add Patient")
        print("2. View Patients")
        print("3. Search Patient")
        print("4. Delete Patient")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_patient()
        elif choice == "2":
            view_patients()
        elif choice == "3":
            search_patient()
        elif choice == "4":
            delete_patient()
        elif choice == "5":
            print("Thank you!")
            break
        else:
            print("Invalid choice! Please try again.\n")



menu()
