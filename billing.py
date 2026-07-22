def billing_management():

    bills = []

    while True:
        print("\n===== BILLING MANAGEMENT =====")
        print("1. Add Bill")
        print("2. View Bills")
        print("3. Search Bill")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            bill = {
                "ID": input("Bill ID: "),
                "Patient": input("Patient Name: "),
                "Treatment": input("Treatment: "),
                "Amount": input("Amount: ")
            }

            bills.append(bill)
            print("Bill Added Successfully!")

        elif choice == "2":

            if len(bills) == 0:
                print("No Bills Found.")

            else:
                for bill in bills:
                    print("-------------------")
                    print("ID:", bill["ID"])
                    print("Patient:", bill["Patient"])
                    print("Treatment:", bill["Treatment"])
                    print("Amount:", bill["Amount"])

        elif choice == "3":

            search_id = input("Enter Bill ID to Search: ")

            found = False

            for bill in bills:
                if bill["ID"] == search_id:
                    print("Bill Found!")
                    print("Patient:", bill["Patient"])
                    print("Treatment:", bill["Treatment"])
                    print("Amount:", bill["Amount"])
                    found = True
                    break

            if not found:
                print("Bill Not Found.")

        elif choice == "4":
            break

        else:
            print("Invalid Choice!")

if __name__ == "__main__":
    billing_management()