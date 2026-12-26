 Python Automation Toolkit

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Tests](https://img.shields.io/badge/Tests-19%20Passing-brightgreen)

A collection of practical Python automation tools designed to simplify everyday tasks, process data, and reduce repetitive manual work.

 Project Overview

Python Automation Toolkit brings together reusable Python utilities for file management, CSV data processing, and student marks calculation.

 Features

 1. Smart File Organizer
- Automatically categorizes files by extension.
- Supports images, documents, videos, audio, archives, spreadsheets, and code.
- Preview mode before moving files.
- Prevents accidental file overwrites.
- Handles file operation errors.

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
- Determines pass/fail status.
- Validates student names and marks.

 Demo

The toolkit processes student records and calculates their academic results.

![Python Automation Toolkit Demo](screenshots/toolkit_demo.png)

 Technology Stack

- Python 3.10+
- Python Standard Library
- pytest
- Ruff
- Git and GitHub

 Project Structure

```text
python-automation-toolkit/
├── examples/
│   ├── sample_students.csv
│   └── toolkit_demo.py
├── screenshots/
│   └── toolkit_demo.png
├── src/
│   └── automation_toolkit/
│       ├── csv_tools/
│       ├── marks/
│       └── organizer/
├── tests/
│   ├── test_csv_processor.py
│   ├── test_file_organizer.py
│   └── test_marks_calculator.py
├── .gitignore
├── LICENSE.txt
├── pyproject.toml
└── README.md
```

 Installation

Clone the repository:

```bash
git clone https://github.com/muhammadkashif730/python-automation-toolkit.git
cd python-automation-toolkit
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\activate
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

export_csv(
    "output.csv",
    ["Name", "Marks"],
    [{"Name": "Ali", "Marks": 90}]
)
```

Student Marks Calculator

```python
from automation_toolkit.marks.marks_calculator import calculate_result

result = calculate_result("Ali", [85, 90, 95])

print(result)
```

 Run the Demonstration

```bash
python examples/toolkit_demo.py
```

 Testing

Run the automated test suite:

```bash
python -m pytest -v
```

Run code quality checks:

```bash
ruff check .
ruff format --check .
```

 Current Quality Results

- 19 automated tests passing.
- Ruff lint checks passing.
- Python files formatted successfully.

 Project Goals

This project demonstrates practical programming skills in:

- File system automation.
- CSV data processing.
- Input validation.
- Error handling.
- Modular software architecture.
- Automated testing.
- Code quality practices.

 Future Improvements

- Additional file management capabilities.
- More CSV transformation operations.
- Expanded student reporting.
- Additional automated tests.
- Further reusable automation utilities.

 License

This project is licensed under the MIT License. See [LICENSE.txt](LICENSE.txt).

---

**Developed by Muhammad Kashif**

[GitHub Repository](https://github.com/muhammadkashif730/python-automation-toolkit)