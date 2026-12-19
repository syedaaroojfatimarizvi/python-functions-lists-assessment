# Python Functions & Lists Assessment

<p align="center">
  <a href="https://htmlpreview.github.io/?https://github.com/syedaaroojfatimarizvi/python-functions-lists-assessment/blob/main/index.html">
    <img src="https://img.shields.io/badge/%E2%96%B6%20Open%20Live%20Preview-222222?style=for-the-badge&labelColor=C6EF65" alt="Open Live Preview">
  </a>
</p>

<p align="center"><sub>Opens <code>index.html</code>, an editorial browser preview of this project. The preview is a JavaScript demonstration and does not run the original Python files.</sub></p>

## Project Overview

This project contains two separate Python programs created for the Functions, Strings and Lists assessment. The programs practise reusable functions, string handling, lists, loops, input validation, calculations, and formatted output.

## Project Structure

```text
python-functions-lists-assessment/
├── result_card_generator.py
├── class_marks_analyzer.py
├── index.html
└── README.md
```

## 1. Student Result Card Generator

**File:** `result_card_generator.py`

This program asks for one student's name, roll number, and marks in five subjects. It calculates total marks, percentage, grade, and pass/fail status, then prints a formatted result card.

### Features
- Collects a student's name, roll number, and marks in five subjects.
- Cleans the name using `strip()` and `title()`.
- Validates the roll number using `isdigit()`.
- Validates marks to ensure they are numeric and between 0 and 100.
- Calculates total marks and percentage.
- Assigns grades using the required grading scale.
- Declares the student Fail if any subject mark is below 40.
- Displays the result using f-strings, including percentage to two decimal places.

### Grading Criteria

| Percentage | Grade |
|---|---|
| 90 or above | A+ |
| 80 to below 90 | A |
| 70 to below 80 | B |
| 60 to below 70 | C |
| 50 to below 60 | D |
| Below 50 | Fail |

**Important:** The percentage-based grade and the final pass/fail result are displayed separately. A student with any subject below 40 receives a `FAIL` result even if the overall percentage is high.

## 2. Class Marks Analyzer

**File:** `class_marks_analyzer.py`

This program asks how many students are in the class, collects each student's name and marks, and analyses the class results.

### Features
- Validates that the number of students is a positive whole number.
- Stores student names and marks in separate lists.
- Uses `append()` to add each student's information.
- Validates every mark to ensure it is numeric and between 0 and 100.
- Calculates the class average, highest marks, and lowest marks.
- Displays all students tied for the highest or lowest marks.
- Counts students who passed (50 or above) and failed (below 50).
- Lists students who scored above the class average.
- Displays marks sorted from highest to lowest.

## 3. Python Concepts Used

### Functions
- Defining functions with `def`
- Parameters and arguments
- Returning values with `return`
- Calling functions

### Strings
- `strip()`
- `title()`
- `isdigit()`
- f-strings
- String formatting

### Lists and Built-in Functions
- Creating lists
- `append()`
- Looping through lists
- `len()`
- `sum()`
- `max()`
- `min()`
- `sorted()`

### Other Concepts
- Variables and data types
- `input()` and type conversion
- `if`, `elif`, and `else`
- `for` and `while` loops
- `try` and `except` for invalid input
- `zip()` and `any()`
- Comments and proper indentation

## 4. How to Run the Programs

### Requirements
- Python 3
- VS Code or another Python editor (optional)

Open a terminal in the project folder and run either program separately.

**Run the Student Result Card Generator:**

```bash
python result_card_generator.py
```

**Run the Class Marks Analyzer:**

```bash
python class_marks_analyzer.py
```

On some systems, use `python3` instead of `python`.

**View the project preview:** click the **Open Live Preview** button at the top of this page, or open `index.html` in any web browser.

## 5. Sample Input and Output

### Program 1: Student Result Card Generator

**Sample Input**

```text
Enter Student Name:   arooj fatima
Enter Roll Number: 1025
Enter marks for English (0-100): 85
Enter marks for Mathematics (0-100): 92
Enter marks for Computer (0-100): 88
Enter marks for Physics (0-100): 78
Enter marks for Statistics (0-100): 90
```

**Sample Output**

```text
==========================================
          STUDENT RESULT CARD
==========================================
Student Name : Arooj Fatima
Roll Number  : 1025
------------------------------------------
English       : 85
Mathematics   : 92
Computer      : 88
Physics       : 78
Statistics    : 90
------------------------------------------
Total Marks  : 433 / 500
Percentage   : 86.60%
Grade        : A
Result       : PASS
==========================================
```

### Program 2: Class Marks Analyzer

**Sample Input**

```text
Enter number of students: 4

Student 1
Enter student name: Ali
Enter marks for Ali (0-100): 85

Student 2
Enter student name: Sara
Enter marks for Sara (0-100): 92

Student 3
Enter student name: Ahmed
Enter marks for Ahmed (0-100): 45

Student 4
Enter student name: Ayesha
Enter marks for Ayesha (0-100): 78
```

**Sample Output**

```text
================================================
               CLASS MARKS ANALYZER
================================================
Total Students : 4
Class Average  : 75.00
Highest Marks  : 92 (Sara)
Lowest Marks   : 45 (Ahmed)
Passed Students: 3
Failed Students: 1

Students Above Class Average:
- Ali: 85
- Sara: 92
- Ayesha: 78

Marks in Descending Order:
['92', '85', '78', '45']
================================================
```

## 6. Unit Cases & Test Cases

The following cases should be run manually or through test input before submission. A test should be marked Passed only after its actual result has been checked.

### Program 1: Student Result Card Generator

| Test ID | Test Input / Condition | Expected Result |
|---|---|---|
| RC01 | Marks: 95, 92, 90, 94, 99 | Grade A+, PASS |
| RC02 | Marks: 85, 82, 88, 80, 85 | Grade A, PASS |
| RC03 | Marks: 75, 72, 78, 70, 75 | Grade B, PASS |
| RC04 | Marks: 65, 62, 68, 60, 65 | Grade C, PASS |
| RC05 | Marks: 55, 52, 58, 50, 55 | Grade D, PASS |
| RC06 | Marks: 95, 95, 35, 95, 95 | Percentage-based grade A+, but result FAIL |
| RC07 | Enter -5 as a subject mark | Reject and ask again |
| RC08 | Enter 105 as a subject mark | Reject and ask again |
| RC09 | Enter `abc` as a subject mark | Reject and ask again |
| RC10 | Enter `12A` as roll number | Reject and ask again |
| RC11 | Enter name with leading/trailing spaces | Display cleaned title-case name |

### Program 2: Class Marks Analyzer

| Test ID | Test Input / Condition | Expected Result |
|---|---|---|
| CA01 | Four students with marks 85, 92, 45, 78 | Average 75.00; 3 pass and 1 fail |
| CA02 | Enter -1 as marks | Reject and ask again |
| CA03 | Enter 101 as marks | Reject and ask again |
| CA04 | Enter text instead of marks | Reject and ask again |
| CA05 | All students score 50 or above | Failed count is 0 |
| CA06 | All students score below 50 | Passed count is 0 |
| CA07 | Two students share the highest mark | Display both names |
| CA08 | Two students share the lowest mark | Display both names |
| CA09 | Marks are entered in random order | Display descending order |
| CA10 | Enter 0 as number of students | Reject and ask again |

### Test Result Record

| Program | Test Cases | Execution Status |
|---|---|---|
| Student Result Card Generator | RC01–RC11 | Run and verify before submission |
| Class Marks Analyzer | CA01–CA10 | Run and verify before submission |

**Note:** Do not report a test as passed until you have executed the program with that input and confirmed the output.

### Actual Execution Checks

The following automated checks were executed with Python 3.13.5 while preparing this project:

| Check | Result |
|---|---|
| `result_card_generator.py` syntax check | Passed |
| `class_marks_analyzer.py` syntax check | Passed |
| Result card normal-input smoke test | Passed |
| Class analyzer normal-input smoke test | Passed |
| Below-40 subject forces FAIL | Passed |
| Invalid class marks are rejected and re-requested | Passed |

These are execution checks for the scenarios shown above. The remaining manual test cases should also be demonstrated before final LMS submission.

## 7. Author Details

- **Name:** Syeda Arooj Fatima Rizvi
- **GitHub Username:** syedaaroojfatimarizvi
- **GitHub Profile:** https://github.com/syedaaroojfatimarizvi
- **Email:** aroojrizvidev@gmail.com

## 8. Conclusion

This project demonstrates the practical use of Python functions, strings, and lists through two simple student-related applications. It provides practice in writing reusable functions, validating user input, processing lists, calculating results, and presenting information in a clear format.
