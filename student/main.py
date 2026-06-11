from student import Student
from utils import welcome, line
from data import students_data


welcome()

all_students = []

for item in students_data:

    student = Student(
        item["name"],
        item["age"],
        item["course"]
    )

    all_students.append(student)


for student in all_students:
    student.show_info()
    line()