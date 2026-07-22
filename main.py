from doctors import doctor_management

while True:
    print("\n===== MAIN MENU =====")
    print("1. Patient Management")
    print("2. Doctor Management")
    print("3. Appointment")
    print("4. Billing")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Patient Management Selected")

    elif choice == "2":
        doctor_management()

    elif choice == "3":
        print("Appointment Selected")

    elif choice == "4":
        print("Billing Selected")

    elif choice == "5":
        print("Thank you for using Hospital Management System.")
        break

    else:
        print("Invalid Choice! Try Again.")