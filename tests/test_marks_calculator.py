import pytest

from automation_toolkit.marks.marks_calculator import calculate_result


def test_calculate_student_result():
    result = calculate_result("Ali", [85, 90, 95])

    assert result["student_name"] == "Ali"
    assert result["total_marks"] == 270
    assert result["maximum_marks"] == 300
    assert result["percentage"] == 90.0
    assert result["grade"] == "A+"
    assert result["status"] == "Pass"


def test_failed_student():
    result = calculate_result("Sara", [20, 30, 35])

    assert result["grade"] == "F"
    assert result["status"] == "Fail"


def test_empty_student_name():
    with pytest.raises(ValueError):
        calculate_result("", [80, 90])


def test_empty_marks():
    with pytest.raises(ValueError):
        calculate_result("Ali", [])


def test_invalid_marks():
    with pytest.raises(ValueError):
        calculate_result("Ali", [80, 110])


def test_invalid_maximum_marks():
    with pytest.raises(ValueError):
        calculate_result("Ali", [80], max_marks=0)
