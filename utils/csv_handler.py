import pandas as pd
import json
import os

from models.student import Student


class CSVHandler:

    def save(self, students, file_path="students.csv"):

        data = []

        for student in students:
            data.append({
                "name": student.name,
                "roll_no": student.roll_no,
                "marks": json.dumps(student.marks),
                "total": student.calculate_total(),
                "average": student.calculate_average(),
                "grade": student.calculate_grade()
            })

        df = pd.DataFrame(data)
        df.to_csv(file_path, index=False)

        print("CSV file saved successfully!")

    def load(self, file_path="students.csv"):

        if not os.path.exists(file_path):
            return []

        df = pd.read_csv(file_path, dtype={"roll_no": str})

        students = []

        for _, row in df.iterrows():

            student = Student(
                name=row["name"],
                roll_no=row["roll_no"],
                marks=json.loads(row["marks"])
            )

            students.append(student)

        return students