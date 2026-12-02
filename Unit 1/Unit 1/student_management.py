"""
Student Record and Academic Management System
Python Programming - Unit 1
Console-based beginner project

Subjects: Mathematics, Physics, Chemistry, Computer Science, English
Marks per subject: 0 to 100
Attendance: 0 to 100 percent
"""

students = []
SUBJECTS = ["Mathematics", "Physics", "Chemistry", "Computer Science", "English"]


def find_student(roll_number):
    """Return the student dictionary for a roll number, or None."""
    for student in students:
        if student["roll_number"].lower() == roll_number.lower():
            return student
    return None


def calculate_total(marks):
    """Return the sum of marks."""
    return sum(marks.values())


def calculate_average(marks):
    """Return the average marks across the subjects."""
    return calculate_total(marks) / len(marks)


def calculate_grade(average):
    """Assign a grade using the project grading scale."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    elif average >= 50:
        return "E"
    else:
        return "F"


def read_integer(prompt, minimum, maximum):
    """Read an integer within an inclusive range."""
    while True:
        try:
            value = int(input(prompt).strip())
            if minimum <= value <= maximum:
                return value
            print(f"Error: Enter a whole number from {minimum} to {maximum}.")
        except ValueError:
            print("Error: Please enter a valid whole number.")


def read_percentage(prompt):
    """Read a percentage from 0 to 100, allowing decimals."""
    while True:
        try:
            value = float(input(prompt).strip())
            if 0 <= value <= 100:
                return value
            print("Error: Enter a value from 0 to 100.")
        except ValueError:
            print("Error: Please enter a valid number.")


def add_student():
    print("\n--- Add Student ---")
    roll_number = input("Enter roll number: ").strip()
    if not roll_number:
        print("Error: Roll number cannot be empty.")
        return
    if find_student(roll_number):
        print("Error: This roll number already exists.")
        return

    name = input("Enter student name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return
    department = input("Enter department: ").strip()
    if not department:
        print("Error: Department cannot be empty.")
        return
    semester = read_integer("Enter semester (1-8): ", 1, 8)

    marks = {}
    for subject in SUBJECTS:
        marks[subject] = read_percentage(f"Enter marks in {subject} (0-100): ")

    attendance = read_percentage("Enter attendance percentage (0-100): ")
    total = calculate_total(marks)
    average = calculate_average(marks)
    grade = calculate_grade(average)

    student = {
        "roll_number": roll_number,
        "name": name,
        "department": department,
        "semester": semester,
        "marks": marks,
        "attendance": attendance,
        "total": total,
        "average": average,
        "grade": grade,
    }
    students.append(student)
    print(f"Student '{name}' added successfully.")


def display_student(student):
    print("\n--- Student Academic Details ---")
    print(f"Roll Number : {student['roll_number']}")
    print(f"Name        : {student['name']}")
    print(f"Department  : {student['department']}")
    print(f"Semester    : {student['semester']}")
    print(f"Attendance  : {student['attendance']:.2f}%")
    print("Subject Marks:")
    for subject, mark in student["marks"].items():
        print(f"  {subject:<20}: {mark:.2f}")
    print(f"Total Marks : {student['total']:.2f} / {len(SUBJECTS) * 100}")
    print(f"Average     : {student['average']:.2f}%")
    print(f"Grade       : {student['grade']}")


def display_all_students():
    print("\n--- All Student Records ---")
    if not students:
        print("No student records available.")
        return
    header = f"{'Roll':<12}{'Name':<22}{'Department':<18}{'Sem':<6}{'Average':<10}{'Grade':<7}{'Attendance':<12}"
    print(header)
    print("-" * len(header))
    for student in students:
        print(f"{student['roll_number']:<12}{student['name']:<22}"
              f"{student['department']:<18}{student['semester']:<6}"
              f"{student['average']:<10.2f}{student['grade']:<7}"
              f"{student['attendance']:<12.2f}")


def search_student():
    print("\n--- Search Student ---")
    roll_number = input("Enter roll number to search: ").strip()
    student = find_student(roll_number)
    if student:
        display_student(student)
    else:
        print("Student not found.")


def display_results():
    print("\n--- Calculate and Display Academic Results ---")
    roll_number = input("Enter roll number: ").strip()
    student = find_student(roll_number)
    if student:
        student["total"] = calculate_total(student["marks"])
        student["average"] = calculate_average(student["marks"])
        student["grade"] = calculate_grade(student["average"])
        print(f"Total: {student['total']:.2f} / {len(SUBJECTS) * 100}")
        print(f"Average: {student['average']:.2f}%")
        print(f"Grade: {student['grade']}")
    else:
        print("Student not found.")


def display_menu():
    print("\n===== STUDENT RECORD AND ACADEMIC MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Search Student")
    print("4. Calculate and Display Academic Results")
    print("5. Display Student Details")
    print("6. Exit")


def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ").strip()
        if choice == "1":
            add_student()
        elif choice == "2":
            display_all_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            display_results()
        elif choice == "5":
            roll_number = input("Enter roll number: ").strip()
            student = find_student(roll_number)
            if student:
                display_student(student)
            else:
                print("Student not found.")
        elif choice == "6":
            print("Thank you for using the Student Record and Academic Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    main()
