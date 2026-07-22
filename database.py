# database.py

patients = []

doctors = []

appointments = []

bills = []


def show_database():
    print("\n===== DATABASE RECORDS =====")

    print("\nPatients:")
    print(patients)

    print("\nDoctors:")
    print(doctors)

    print("\nAppointments:")
    print(appointments)

    print("\nBills:")
    print(bills)


if __name__ == "__main__":
    show_database()