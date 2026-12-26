import pytest

from automation_toolkit.csv_tools.csv_processor import (
    export_csv,
    read_csv,
)


def test_read_csv(tmp_path):
    file = tmp_path / "students.csv"
    file.write_text("Name,Marks\nAli,85\nSara,90\n", encoding="utf-8")

    result = read_csv(file)

    assert result["columns"] == ["Name", "Marks"]
    assert result["row_count"] == 2
    assert result["column_count"] == 2
    assert result["rows"][0]["Name"] == "Ali"


def test_export_csv(tmp_path):
    file = tmp_path / "output.csv"

    export_csv(
        file,
        ["Name", "Marks"],
        [{"Name": "Ali", "Marks": 85}],
    )

    result = read_csv(file)

    assert result["row_count"] == 1
    assert result["rows"][0]["Name"] == "Ali"


def test_missing_csv_raises_error(tmp_path):
    with pytest.raises(FileNotFoundError):
        read_csv(tmp_path / "missing.csv")


def test_empty_csv_raises_error(tmp_path):
    file = tmp_path / "empty.csv"
    file.write_text("", encoding="utf-8")

    with pytest.raises(ValueError):
        read_csv(file)


def test_export_without_columns_raises_error(tmp_path):
    with pytest.raises(ValueError):
        export_csv(tmp_path / "output.csv", [], [])
