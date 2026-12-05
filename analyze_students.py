"""
Student Performance Analysis
Beginner project using Python's built-in csv and statistics modules.
Dataset is fictional and created for learning purposes.
Run: python analyze_students.py
"""
import csv
from statistics import mean

FILE_NAME = "student_scores.csv"
SUBJECTS = ["python_score", "sql_score", "dbms_score"]

def load_students(filename):
    with open(filename, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def main():
    students = load_students(FILE_NAME)
    if not students:
        print("No student records found.")
        return

    print("STUDENT PERFORMANCE ANALYSIS")
    print("=" * 34)
    print(f"Number of students: {len(students)}")

    print("\nAverage score by subject:")
    for subject in SUBJECTS:
        scores = [int(student[subject]) for student in students]
        print(f"- {subject.replace('_score', '').upper()}: {mean(scores):.2f}")

    student_averages = []
    for student in students:
        scores = [int(student[subject]) for subject in SUBJECTS]
        student_averages.append((student["student_name"], mean(scores)))

    student_averages.sort(key=lambda item: item[1], reverse=True)

    print("\nStudent averages (highest first):")
    for name, average in student_averages:
        print(f"- {name}: {average:.2f}")

    pass_count = sum(1 for _, average in student_averages if average >= 60)
    print(f"\nStudents with average score >= 60: {pass_count}/{len(students)}")
    print(f"Students with average score < 60: {len(students) - pass_count}/{len(students)}")

    attendance = [int(student["attendance_percent"]) for student in students]
    print(f"\nAverage attendance: {mean(attendance):.2f}%")

    print("\nNote: This is a small fictional sample. It cannot establish that attendance causes higher scores.")

if __name__ == "__main__":
    main()
