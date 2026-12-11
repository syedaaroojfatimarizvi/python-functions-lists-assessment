# Class Marks Analyzer
# This program stores and analyses the marks of all students in a class.


def get_valid_student_count():
    # Keeps asking until the user enters a positive whole number of students.
    while True:
        try:
            count = int(input("Enter number of students: "))
            if count > 0:
                return count
            print("Please enter a number greater than zero.")
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def get_valid_marks(student_name):
    # Keeps asking until the student's marks are a valid number from 0 to 100.
    while True:
        try:
            marks = float(input(f"Enter marks for {student_name} (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Invalid marks. Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a numeric value.")


def get_student_names_above_average(names, marks, average):
    # Returns the names and marks of students whose marks exceed the class average.
    return [
        (name, mark)
        for name, mark in zip(names, marks)
        if mark > average
    ]


def display_class_analysis(names, marks):
    # Calculates class statistics and displays the complete analysis.
    class_average = sum(marks) / len(marks)
    highest_marks = max(marks)
    lowest_marks = min(marks)

    highest_scorers = [
        names[index]
        for index in range(len(marks))
        if marks[index] == highest_marks
    ]
    lowest_scorers = [
        names[index]
        for index in range(len(marks))
        if marks[index] == lowest_marks
    ]

    passed_count = sum(1 for mark in marks if mark >= 50)
    failed_count = len(marks) - passed_count
    above_average_students = get_student_names_above_average(
        names, marks, class_average
    )

    print("\n" + "=" * 48)
    print("               CLASS MARKS ANALYZER")
    print("=" * 48)
    print(f"Total Students : {len(names)}")
    print(f"Class Average  : {class_average:.2f}")
    print(f"Highest Marks  : {highest_marks:g} ({', '.join(highest_scorers)})")
    print(f"Lowest Marks   : {lowest_marks:g} ({', '.join(lowest_scorers)})")
    print(f"Passed Students: {passed_count}")
    print(f"Failed Students: {failed_count}")

    print("\nStudents Above Class Average:")
    if above_average_students:
        for name, mark in above_average_students:
            print(f"- {name}: {mark:g}")
    else:
        print("No students scored above the class average.")

    print("\nMarks in Descending Order:")
    print([f"{mark:g}" for mark in sorted(marks, reverse=True)])
    print("=" * 48)


def main():
    # Collects student names and marks, then calls the analysis function.
    student_names = []
    student_marks = []

    student_count = get_valid_student_count()

    for student_number in range(1, student_count + 1):
        print(f"\nStudent {student_number}")
        while True:
            student_name = input("Enter student name: ").strip().title()
            if student_name:
                break
            print("Name cannot be empty. Please try again.")

        marks = get_valid_marks(student_name)

        student_names.append(student_name)
        student_marks.append(marks)

    display_class_analysis(student_names, student_marks)


if __name__ == "__main__":
    main()
