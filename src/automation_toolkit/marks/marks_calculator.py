def calculate_result(
    student_name: str,
    marks: list[float],
    max_marks: float = 100,
) -> dict:
    """Calculate a student's total, percentage, grade, and result."""

    if not student_name.strip():
        raise ValueError("Student name cannot be empty.")

    if not marks:
        raise ValueError("At least one subject mark is required.")

    if max_marks <= 0:
        raise ValueError("Maximum marks must be greater than zero.")

    for mark in marks:
        if not isinstance(mark, (int, float)) or isinstance(mark, bool):
            raise ValueError("Marks must be numeric.")

        if mark < 0 or mark > max_marks:
            raise ValueError(f"Each mark must be between 0 and {max_marks}.")

    total = sum(marks)
    maximum_total = len(marks) * max_marks
    percentage = (total / maximum_total) * 100

    if percentage >= 90:
        grade = "A+"
    elif percentage >= 80:
        grade = "A"
    elif percentage >= 70:
        grade = "B"
    elif percentage >= 60:
        grade = "C"
    elif percentage >= 50:
        grade = "D"
    else:
        grade = "F"

    return {
        "student_name": student_name.strip(),
        "total_marks": total,
        "maximum_marks": maximum_total,
        "percentage": round(percentage, 2),
        "grade": grade,
        "status": "Pass" if percentage >= 40 else "Fail",
    }
