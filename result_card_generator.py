# Student Result Card Generator
# This program collects one student's details and generates a result card.

SUBJECTS = ["English", "Mathematics", "Computer", "Physics", "Statistics"]


def format_name(name):
    # Removes extra spaces and capitalizes each word in the student's name.
    return name.strip().title()


def get_valid_roll_number():
    # Keeps asking until the user enters a roll number containing digits only.
    while True:
        roll_number = input("Enter Roll Number: ").strip()
        if roll_number.isdigit():
            return roll_number
        print("Invalid roll number. Please enter digits only.")


def get_valid_marks(subject):
    # Keeps asking until the subject marks are a valid number from 0 to 100.
    while True:
        try:
            marks = float(input(f"Enter marks for {subject} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Invalid marks. Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def calculate_percentage(total, max_total):
    # Calculates and returns the percentage from the obtained and maximum marks.
    return (total / max_total) * 100


def get_grade(percentage):
    # Returns the grade that matches the student's percentage.
    if percentage >= 90:
        return "A+"
    elif percentage >= 80:
        return "A"
    elif percentage >= 70:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 50:
        return "D"
    else:
        return "Fail"


def main():
    # Collects student information, calculates the result, and prints the result card.
    print("=" * 42)
    print("          STUDENT RESULT CARD")
    print("=" * 42)

    while True:
        student_name = input("Enter Student Name: ")
        if student_name.strip():
            student_name = format_name(student_name)
            break
        print("Name cannot be empty. Please try again.")

    roll_number = get_valid_roll_number()

    marks_list = []
    for subject in SUBJECTS:
        marks_list.append(get_valid_marks(subject))

    total_marks = sum(marks_list)
    maximum_marks = len(SUBJECTS) * 100
    percentage = calculate_percentage(total_marks, maximum_marks)
    grade = get_grade(percentage)

    # A student fails if even one subject has marks below 40.
    if any(mark < 40 for mark in marks_list):
        result = "FAIL"
    else:
        result = "PASS"

    print("\n" + "=" * 42)
    print("          STUDENT RESULT CARD")
    print("=" * 42)
    print(f"Student Name : {student_name}")
    print(f"Roll Number  : {roll_number}")
    print("-" * 42)

    for subject, marks in zip(SUBJECTS, marks_list):
        print(f"{subject:<14}: {marks:g}")

    print("-" * 42)
    print(f"Total Marks  : {total_marks:g} / {maximum_marks}")
    print(f"Percentage   : {percentage:.2f}%")
    print(f"Grade        : {grade}")
    print(f"Result       : {result}")
    print("=" * 42)


if __name__ == "__main__":
    main()
