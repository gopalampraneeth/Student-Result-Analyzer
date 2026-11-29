from services.result_manager import ResultManager
from models.student import Student


def get_marks():

    marks = {}

    while True:
        subject = input("Enter subject name (type done to stop): ")

        if subject.lower() == "done":
            break

        try:
            mark = float(input(f"Enter {subject} subject marks: "))

            if mark < 0 or mark > 100:
                print("Marks should be between 0 and 100.")
                continue

            marks[subject] = mark

        except ValueError:
            print("Please enter a valid number.")

    return marks


def main():

    manager = ResultManager()

    while True:

        print("\n=== Student Result Analyzer ===")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Find Topper")
        print("4. Export Students to CSV")
        print("5. Import Students from CSV")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            name = input("Enter student name: ")
            roll_no = input("Enter student roll number: ")

            marks = get_marks()

            if not marks:
                print("Student must have at least one subject.")
                continue

            student = Student(name, roll_no, marks)
            manager.add_student(student)

        elif choice == "2":

            students = manager.get_all_students()

            if not students:
                print("No students available.")

            else:
                print("\n=== All Students ===")

                for student in students:
                    print(student)

        elif choice == "3":

            topper = manager.find_topper()

            if topper:
                print("\n=== Class Topper ===")
                print(topper)

            else:
                print("No students available.")

        elif choice == "4":

            manager.export_csv()

        elif choice == "5":

            manager.import_csv()

        elif choice == "6":

            print("Exiting...")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()