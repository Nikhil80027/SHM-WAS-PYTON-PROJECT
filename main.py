from operations.add_patient import add_patient=
from operations.view_patient import view_patient
from operations.update_patient import update_patient


def main():

    while True:

        print("\n===== SHM-WAS MENU =====")
        print("1. Add Patient")
        print("2. View Patient")
        print("3. Update Patient")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_patient()

        elif choice == "2":
            view_patient()

        elif choice == "3":
            update_patient()

        elif choice == "4":
            print("Exiting system...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
