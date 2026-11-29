# 🎓 Student Result Analyzer

A Python-based Student Result Analyzer application designed to manage student records, analyze academic performance, calculate grades, and identify class toppers.

This project is developed using Python Object-Oriented Programming (OOP), modular programming, JSON file handling, and Pandas for CSV operations. Docker is used to containerize the application.

## 🚀 Features

- **Add Student:** Add student details such as name, roll number, and subject-wise marks.
- **View All Students:** Display all registered student records.
- **Find Topper:** Identify the student with the highest total marks.
- **Calculate Total Marks:** Automatically calculate total marks obtained.
- **Calculate Average:** Calculate average marks across all subjects.
- **Grade Calculation:** Automatically assign grades based on student performance.
- **Duplicate Validation:** Prevent adding students with duplicate roll numbers.
- **JSON Storage:** Store and retrieve student records using JSON files.
- **CSV Export:** Export student records into CSV format using Pandas.
- **CSV Import:** Import student records from CSV files.
- **Docker Support:** Run the application inside a Docker container.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| OOP | Code organization and reusability |
| Pandas | CSV data processing |
| JSON | Student data storage |
| CSV | Data import and export |
| Docker | Application containerization |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
student_anlysis/
│
├── models/
│   └── student.py
│
├── services/
│   └── result_manager.py
│
├── utils/
│   ├── file_handler.py
│   └── csv_handler.py
│
├── main.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/gopalampraneeth/student-anlysis.git
```

### 2. Navigate to the Project Directory

```bash
cd student-anlysis
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python main.py
```

## 🐳 Running with Docker

This project supports Docker to run the application in an isolated container environment.

### 1. Build the Docker Image

```bash
docker build -t student-analysis .
```

### 2. Run the Docker Container

**Windows PowerShell:**

```powershell
docker run -it --rm -v "${PWD}:/app" --name student-analysis-container student-analysis
```

The application will start inside the Docker container.

The volume mount allows JSON and CSV files created by the application to remain available in the project directory on your computer.

## 📋 Application Menu

```text
===== STUDENT RESULT ANALYZER =====

1. Add Student
2. View All Students
3. Find Topper
4. Export Students to CSV
5. Import Students from CSV
6. Exit
```

## 📚 Concepts Implemented

- Python Classes and Objects
- Constructors and Instance Methods
- Static Methods
- Object-Oriented Programming
- Modular Programming
- Exception Handling
- File Handling
- JSON Serialization and Deserialization
- Pandas DataFrames
- CSV Import and Export
- Docker Images and Containers

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Developing a modular Python application.
- Implementing Object-Oriented Programming concepts.
- Managing student records and structured data.
- Working with Pandas for data processing.
- Handling JSON and CSV files.
- Building and running Docker containers.
- Organizing Python projects using separate modules.

## 🔮 Future Improvements

- PostgreSQL database integration.
- Database operations using Python.
- REST API development using FastAPI.
- Web-based interface for student management.
- Student performance analytics and visualizations.

## 👨‍💻 Author

**Praneeth**

B.Tech – Computer Science and Data Science

GitHub: [gopalampraneeth](https://github.com/gopalampraneeth)

---

⭐ If you find this project interesting, feel free to explore the repository!