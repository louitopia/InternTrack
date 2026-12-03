from user import student_menu


def main():
    internships = []
    applications = []
    student_profile = {}

    while True:
        print("\n================================")
        print("       WELCOME TO INTERNTRACK")
        print("================================")
        print("1. Student/User")
        print("2. Exit")
        print("================================")

        choice = input("Enter your choice: ")

        if choice == "1":
            student_menu(internships, applications, student_profile)

        elif choice == "2":
            print("\nThank you for using InternTrack!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()