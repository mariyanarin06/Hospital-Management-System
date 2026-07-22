
# ===== PATIENT MANAGEMENT =====

patients = []

while True:
    print("\n===== PATIENT MANAGEMENT =====")
    print("1. Add Patient")
    print("2. View Patients")
    print("3. Search Patient")
    print("4. Delete Patient")
    print("5. Back to Main Menu")

    patient_choice = input("Enter your choice: ")

    if patient_choice == "1":
        print("\nAdd Patient")

        patient_id = input("Enter Patient ID: ")
        name = input("Enter Patient Name: ")
        age = input("Enter Patient Age: ")
        gender = input("Enter Patient Gender: ")
        disease = input("Enter Disease: ")
        phone = input("Enter Phone Number: ")

        patient = {
            "ID": patient_id,
            "Name": name,
            "Age": age,
            "Gender": gender,
            "Disease": disease,
            "Phone": phone
        }

        patients.append(patient)
        print("\nPatient Added Successfully!")

    elif patient_choice == "2":
        print("\n===== Patient List =====")

        if len(patients) == 0:
            print("No Patients Found.")
        else:
            for patient in patients:
                print("---------------------------")
                print("ID      :", patient["ID"])
                print("Name    :", patient["Name"])
                print("Age     :", patient["Age"])
                print("Gender  :", patient["Gender"])
                print("Disease :", patient["Disease"])
                print("Phone   :", patient["Phone"])

    elif patient_choice == "3":
        search_id = input("Enter Patient ID to Search: ")

        found = False

        for patient in patients:
            if patient["ID"] == search_id:
                print("\nPatient Found")
                print("ID      :", patient["ID"])
                print("Name    :", patient["Name"])
                print("Age     :", patient["Age"])
                print("Gender  :", patient["Gender"])
                print("Disease :", patient["Disease"])
                print("Phone   :", patient["Phone"])
                found = True
                break

        if not found:
            print("Patient Not Found.")

    elif patient_choice == "4":
        delete_id = input("Enter Patient ID to Delete: ")

        found = False

        for patient in patients:
            if patient["ID"] == delete_id:
                patients.remove(patient)
                print("Patient Deleted Successfully!")
                found = True
                break

        if not found:
            print("Patient Not Found.")

    elif patient_choice == "5":
        print("Returning to Main Menu...")
        break

    else:
        print("Invalid Choice!")