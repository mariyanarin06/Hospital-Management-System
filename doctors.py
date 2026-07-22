def doctor_management():

    doctors = []

    while True:

        print("\n===== DOCTOR MANAGEMENT =====")
        print("1. Add Doctor")
        print("2. View Doctors")
        print("3. Search Doctor")
        print("4. Delete Doctor")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            doctor_id = input("Enter Doctor ID: ")
            name = input("Enter Doctor Name: ")
            specialization = input("Enter Specialization: ")
            experience = input("Enter Experience (Years): ")
            phone = input("Enter Phone Number: ")

            doctor = {
                "ID": doctor_id,
                "Name": name,
                "Specialization": specialization,
                "Experience": experience,
                "Phone": phone
            }

            doctors.append(doctor)

            print("Doctor Added Successfully!")

        elif choice == "2":

            if len(doctors) == 0:
                print("No Doctors Found.")

            else:
                print("\n===== DOCTOR LIST =====")

                for doctor in doctors:
                    print("-------------------------")
                    print("ID :", doctor["ID"])
                    print("Name :", doctor["Name"])
                    print("Specialization :", doctor["Specialization"])
                    print("Experience :", doctor["Experience"])
                    print("Phone :", doctor["Phone"])

        elif choice == "3":

            search_id = input("Enter Doctor ID to Search: ")

            found = False

            for doctor in doctors:

                if doctor["ID"] == search_id:

                    print("\nDoctor Found")
                    print("ID :", doctor["ID"])
                    print("Name :", doctor["Name"])
                    print("Specialization :", doctor["Specialization"])
                    print("Experience :", doctor["Experience"])
                    print("Phone :", doctor["Phone"])

                    found = True
                    break

            if not found:
                print("Doctor Not Found.")

        elif choice == "4":

            delete_id = input("Enter Doctor ID to Delete: ")

            found = False

            for doctor in doctors:

                if doctor["ID"] == delete_id:
                    doctors.remove(doctor)
                    print("Doctor Deleted Successfully!")
                    found = True
                    break

            if not found:
                print("Doctor Not Found.")

        elif choice == "5":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    doctor_management()