from models.student import Student
from utils.file_handler import Filehandler
from utils.csv_handler import CSVHandler


class ResultManager:

    def __init__(self):
        self.file_handler = Filehandler()
        self.csv_handler = CSVHandler()
        self.student = self.load_student()

    def add_student(self, student: Student):
        for existing in self.student:
            if existing.roll_no == student.roll_no:
                print("Student already exists!")
                return

        self.student.append(student)
        self.save_student()

    def find_student(self, roll_no: str):
        for student in self.student:
            if student.roll_no == roll_no:
                return student

        return None

    def get_all_students(self):
        return self.student.copy()

    def find_topper(self):
        if not self.student:
            return None

        return max(
            self.student,
            key=lambda student: student.calculate_total()
        )

    def save_student(self):
        data = []

        for student in self.student:
            data.append(student.to_dict())

        self.file_handler.save(data)

    def load_student(self):
        data = self.file_handler.load()
        students = []

        for item in data:
            student_obj = Student.from_dict(item)
            students.append(student_obj)

        return students

    # Export students to CSV
    def export_csv(self):
        self.csv_handler.save(self.student)

    # Import students from CSV
    def import_csv(self):
        csv_students = self.csv_handler.load()

        for csv_student in csv_students:
            existing = self.find_student(csv_student.roll_no)

            if existing is None:
                self.student.append(csv_student)

        self.save_student()
        print("CSV data imported successfully!")