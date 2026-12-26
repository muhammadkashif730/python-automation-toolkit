Python Automation Toolkit

A collection of practical Python automation tools designed to simplify everyday tasks, process data, and reduce repetitive manual work.

 Features

 1. Smart File Organizer
- Automatically categorizes files by extension.
- Supports images, documents, videos, audio, archives, spreadsheets, and code.
- Preview mode before moving files.
- Prevents accidental file overwrites.
- Handles errors safely.

2. CSV Data Processor
- Reads CSV files.
- Extracts column names and rows.
- Reports row and column counts.
- Exports structured data into CSV files.
- Handles missing and empty files.

3. Student Marks Calculator
- Calculates total and maximum marks.
- Calculates percentages.
- Assigns grades automatically.
- Determines pass or fail status.
- Validates student names and marks.

Technology Stack

- Python 3.10+
- Python Standard Library
- pytest
- Ruff

Project Structure

```text
Python-Automation-Toolkit/
│
├── docs/
├── examples/
├── screenshots/
├── src/
│   └── automation_toolkit/
│       ├── csv_tools/
│       │   └── csv_processor.py
│       ├── marks/
│       │   └── marks_calculator.py
│       └── organizer/
│           ├── file_organizer.py
│           └── __main__.py
│
├── tests/
├── .gitignore
├── pyproject.toml
└── README.md
```

Installation

Clone the repository:

```bash
git clone YOUR_REPOSITORY_URL
cd Python-Automation-Toolkit
```

Create a virtual environment:

```bash
python -m venv .venv
```

Install the project and development dependencies:

```bash
python -m pip install -e ".[dev]"
```

Usage

File Organizer

Preview file organization:

```bash
python -m automation_toolkit.organizer "PATH_TO_FOLDER"
```

Apply file organization:

```bash
python -m automation_toolkit.organizer "PATH_TO_FOLDER" --apply
```

CSV Processor

```python
from automation_toolkit.csv_tools.csv_processor import read_csv, export_csv

data = read_csv("students.csv")

print(data["columns"])
print(data["rows"])
print(data["row_count"])

export_csv("output.csv", ["Name", "Marks"], [{"Name": "Ali", "Marks": 90}])
```

 Student Marks Calculator

```python
from automation_toolkit.marks.marks_calculator import calculate_result

result = calculate_result("Ali", [85, 90, 95])

print(result)
```

Running Tests

Run the automated test suite:

```bash
python -m pytest -v
```

Run code quality checks:

```bash
ruff check .
```

Format Python files:

```bash
ruff format .
```

Current Test Results

19 automated tests passing.

The test suite covers file organization, CSV processing, marks calculation, and error handling.

Project Goals

This project demonstrates practical Python programming skills, including:

- File system automation.
- Data processing.
- Input validation.
- Error handling.
- Modular software architecture.
- Automated testing.
- Code quality practices.

License

This project is licensed under the MIT License.

---

                                                                         Python Automation Toolkit
                                                                             Built with Python.