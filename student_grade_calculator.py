"""Student Grade Calculator

This program lets the user manage student grade records using a Student class.
It supports adding students, displaying them, searching by name, showing class
statistics, and loading/saving records from a text file.
"""

from pathlib import Path


class Student:
    """Represent a student and calculate their average and letter grade."""

    def __init__(self, name, student_id, test1, test2, test3):
        self.name = name.strip()
        self.student_id = student_id.strip()
        self.test1 = float(test1)
        self.test2 = float(test2)
        self.test3 = float(test3)
        self.average = self.calculate_average()
        self.grade = self.calculate_grade(self.average)

    def calculate_average(self):
        """Return the average of the three test scores."""
        return round((self.test1 + self.test2 + self.test3) / 3, 2)

    @staticmethod
    def calculate_grade(average):
        """Return the letter grade for the given average score."""
        if average >= 90:
            return "A"
        if average >= 80:
            return "B"
        if average >= 70:
            return "C"
        if average >= 60:
            return "D"
        return "F"

    def to_line(self):
        """Convert the student object to the pipe-delimited file format."""
        return "|".join([
            self.name,
            self.student_id,
            f"{self.test1:.2f}",
            f"{self.test2:.2f}",
            f"{self.test3:.2f}",
            f"{self.average:.2f}",
            self.grade,
        ])

    @classmethod
    def from_line(cls, line):
        """Create a Student from a pipe-delimited record."""
        parts = [part.strip() for part in line.split("|")]
        if len(parts) != 7:
            raise ValueError("Invalid student record format")
        name, student_id, test1, test2, test3, average, grade = parts
        student = cls(name, student_id, test1, test2, test3)
        student.average = float(average)
        student.grade = grade
        return student


def get_numeric_score(prompt):
    """Prompt the user for a numeric score and validate it."""
    while True:
        try:
            value = float(input(prompt).strip())
            if 0 <= value <= 100:
                return value
            print("Please enter a score between 0 and 100.")
        except ValueError:
            print("Invalid number. Please enter a numeric score.")


def add_student(students):
    """Add one student to the list after collecting valid input."""
    name = input("Enter student name: ").strip()
    if not name:
        print("Student name cannot be blank.")
        return

    student_id = input("Enter student ID: ").strip()
    if not student_id:
        print("Student ID cannot be blank.")
        return

    test1 = get_numeric_score("Enter Test 1 score: ")
    test2 = get_numeric_score("Enter Test 2 score: ")
    test3 = get_numeric_score("Enter Test 3 score: ")

    student = Student(name, student_id, test1, test2, test3)
    students.append(student)
    print(f"Student {name} added successfully.")


def display_students(students):
    """Display all students in a formatted table."""
    if not students:
        print("No student records found.")
        return

    print("\nStudent Records")
    print("-" * 110)
    print(f"{'Name':<15} {'ID':<10} {'Test 1':>8} {'Test 2':>8} {'Test 3':>8} {'Average':>10} {'Grade':>6}")
    print("-" * 110)
    for student in students:
        print(
            f"{student.name:<15} {student.student_id:<10} "
            f"{student.test1:>8.2f} {student.test2:>8.2f} {student.test3:>8.2f} "
            f"{student.average:>10.2f} {student.grade:>6}"
        )
    print("-" * 110)


def search_student(students):
    """Search for students by name using a case-insensitive match."""
    query = input("Enter student name to search: ").strip().lower()
    matches = [student for student in students if query in student.name.lower()]

    if not matches:
        print("No student found.")
        return

    print("\nMatching Students")
    for student in matches:
        print(f"{student.name} | {student.student_id} | Avg: {student.average:.2f} | Grade: {student.grade}")


def display_statistics(students):
    """Display highest, lowest, and overall class averages."""
    if not students:
        print("No student records available for statistics.")
        return

    averages = [student.average for student in students]
    highest = max(averages)
    lowest = min(averages)
    overall = sum(averages) / len(averages)

    print("\nClass Statistics")
    print(f"Highest Average: {highest:.2f}")
    print(f"Lowest Average:  {lowest:.2f}")
    print(f"Overall Average: {overall:.2f}")


def save_records(filename, students):
    """Save all student records to a pipe-delimited text file."""
    try:
        path = Path(filename)
        with path.open("w", encoding="utf-8") as file_handle:
            for student in students:
                file_handle.write(student.to_line() + "\n")
        print(f"Records saved to {filename}.")
    except OSError as exc:
        print(f"Error saving records: {exc}")


def load_records(filename):
    """Load all student records from the text file on startup."""
    students = []
    path = Path(filename)

    if not path.exists():
        return students

    try:
        with path.open("r", encoding="utf-8") as file_handle:
            for line in file_handle:
                line = line.strip()
                if line:
                    students.append(Student.from_line(line))
    except OSError as exc:
        print(f"Error loading records: {exc}")
    except ValueError as exc:
        print(f"Error reading records: {exc}")

    return students


def show_menu():
    """Display the main menu options."""
    print("\nStudent Grade Calculator")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Display Class Statistics")
    print("5. Save Records")
    print("6. Exit")


def main():
    """Run the menu-driven program."""
    filename = "student_grades.txt"
    students = load_records(filename)

    while True:
        show_menu()
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            display_statistics(students)
        elif choice == "5":
            save_records(filename, students)
        elif choice == "6":
            save_records(filename, students)
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1 through 6.")


if __name__ == "__main__":
    main()
