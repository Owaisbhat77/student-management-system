"""Student model for the Student Management System."""

from dataclasses import dataclass, asdict


@dataclass
class Student:
    student_id: int
    name: str
    age: int
    course: str
    email: str
    phone: str
    marks: float

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def from_dict(data):
        return Student(
            student_id=int(data["student_id"]),
            name=data["name"],
            age=int(data["age"]),
            course=data["course"],
            email=data["email"],
            phone=str(data["phone"]),
            marks=float(data["marks"]),
        )

    @property
    def grade(self):
        if self.marks >= 90:
            return "A+"
        if self.marks >= 80:
            return "A"
        if self.marks >= 70:
            return "B"
        if self.marks >= 60:
            return "C"
        if self.marks >= 50:
            return "D"
        return "F"

    def __str__(self):
        return (
            f"ID: {self.student_id} | Name: {self.name} | Age: {self.age} | "
            f"Course: {self.course} | Email: {self.email} | Phone: {self.phone} | "
            f"Marks: {self.marks} | Grade: {self.grade}"
        )
