class Student:
    def __init__(self, student_id: int, name: str, grade: str):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def __str__(self) -> str:
        return f"ID: {self.student_id} | Name: {self.name} | Grade: {self.grade.upper()}"
