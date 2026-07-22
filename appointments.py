def appointment_management():

    appointments = []

    while True:

        print("\n===== APPOINTMENT MANAGEMENT =====")
        print("1. Add Appointment")
        print("2. View Appointments")
        print("3. Search Appointment")
        print("4. Delete Appointment")
        print("5. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":

            appointment_id = input("Enter Appointment ID: ")
            patient_name = input("Enter Patient Name: ")
            doctor_name = input("Enter Doctor Name: ")
            date = input("Enter Appointment Date: ")
            time = input("Enter Appointment Time: ")

            appointment = {
                "ID": appointment_id,
                "Patient": patient_name,
                "Doctor": doctor_name,
                "Date": date,
                "Time": time
            }

            appointments.append(appointment)

            print("Appointment Added Successfully!")

        elif choice == "2":

            if len(appointments) == 0:
                print("No Appointments Found.")

            else:
                print("\n===== APPOINTMENT LIST =====")

                for appointment in appointments:
                    print("----------------------------")
                    print("ID :", appointment["ID"])
                    print("Patient :", appointment["Patient"])
                    print("Doctor :", appointment["Doctor"])
                    print("Date :", appointment["Date"])
                    print("Time :", appointment["Time"])

        elif choice == "3":

            search_id = input("Enter Appointment ID to Search: ")

            found = False

            for appointment in appointments:

                if appointment["ID"] == search_id:

                    print("\nAppointment Found")
                    print("ID :", appointment["ID"])
                    print("Patient :", appointment["Patient"])
                    print("Doctor :", appointment["Doctor"])
                    print("Date :", appointment["Date"])
                    print("Time :", appointment["Time"])

                    found = True
                    break

            if not found:
                print("Appointment Not Found.")

        elif choice == "4":

            delete_id = input("Enter Appointment ID to Delete: ")

            found = False

            for appointment in appointments:

                if appointment["ID"] == delete_id:

                    appointments.remove(appointment)

                    print("Appointment Deleted Successfully!")

                    found = True
                    break

            if not found:
                print("Appointment Not Found.")

        elif choice == "5":

            print("Returning to Main Menu...")
            break

        else:

            print("Invalid Choice!")


if __name__ == "__main__":
    appointment_management()