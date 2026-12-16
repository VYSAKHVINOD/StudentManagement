from student import Student


class StudentManager:
    def __init__(self):
        self.students: dict[int, Student] = {}

    def add_student(self, student: Student) -> None:
        if student.student_id in self.students:
            raise ValueError(f"Student ID {student.student_id} already exists.")
        self.students[student.student_id] = student

    def get_student(self, student_id: int) -> Student | None:
        return self.students.get(student_id)

    def update_grade(self, student_id: int, new_grade: str) -> bool:
        student = self.get_student(student_id)
        if student:
            student.grade = new_grade
            return True
        return False

    def remove_student(self, student_id: int) -> bool:
        if student_id in self.students:
            del self.students[student_id]
            return True
        return False

    def list_students(self) -> list[Student]:
        return list(self.students.values())


if __name__ == "__main__":
    manager = StudentManager()
    manager.add_student(Student(101, "Aarav Nair", "A"))
    manager.add_student(Student(102, "Diya Menon", "B+"))
    manager.update_grade(102, "A-")

    for s in manager.list_students():
        print(s)

# Added search feature for PR demo
