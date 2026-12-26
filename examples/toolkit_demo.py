from automation_toolkit.csv_tools.csv_processor import read_csv
from automation_toolkit.marks.marks_calculator import calculate_result


def main():
    csv_path = "examples/sample_students.csv"

    data = read_csv(csv_path)

    print("PYTHON AUTOMATION TOOLKIT")
    print("=" * 35)
    print(f"Students found: {data['row_count']}\n")

    for student in data["rows"]:
        marks = [
            float(student["Math"]),
            float(student["Science"]),
            float(student["English"]),
        ]

        result = calculate_result(student["Name"], marks)

        print(f"Student: {result['student_name']}")
        print(f"Total: {result['total_marks']}/{result['maximum_marks']}")
        print(f"Percentage: {result['percentage']}%")
        print(f"Grade: {result['grade']}")
        print(f"Status: {result['status']}")
        print("-" * 35)


if __name__ == "__main__":
    main()
