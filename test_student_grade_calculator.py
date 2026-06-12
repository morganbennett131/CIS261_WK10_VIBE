import os

from student_grade_calculator import Student, load_records, save_records


def test_calculate_average_and_grade():
    student = Student("Ada", "S1", 90, 85, 95)
    assert student.average == 90.0
    assert student.grade == "A"


def test_save_and_load_round_trip(tmp_path):
    filename = tmp_path / "student_grades.txt"
    student = Student("Bob", "S2", 70, 80, 90)
    save_records(str(filename), [student])

    loaded = load_records(str(filename))

    assert len(loaded) == 1
    assert loaded[0].name == "Bob"
    assert loaded[0].average == 80.0
    assert loaded[0].grade == "B"


def test_search_student_case_insensitive():
    students = [Student("Alice", "S3", 75, 80, 85)]
    matches = [student for student in students if "alice" in student.name.lower()]
    assert len(matches) == 1
