# SWYNEX Final Python Application – Personal Expense Tracker

A modular command-line expense tracker built with Python. Add, list, summarize, and delete expenses. Records are stored locally in JSON.

## Features
- Add expenses with title, amount, category, and optional date.
- List saved expenses and show total/category-wise spending.
- Delete an expense by its ID.
- Validate input and handle application/storage errors.
- Log storage errors to `expense_tracker.log`.
- Include automated unit tests.
- Uses only Python standard-library modules.

## Project structure
```text
SWYNEX-Final-Python-Application/
├── expense_tracker/
│   ├── __init__.py
│   ├── cli.py
│   ├── exceptions.py
│   ├── models.py
│   ├── services.py
│   ├── storage.py
│   └── validators.py
├── tests/test_app.py
├── data/.gitkeep
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements
- Python 3.10 or newer
- No third-party packages

## Setup
Clone/download the repository and open its folder in a terminal. Optional virtual environment:
```bash
python -m venv .venv
```
Windows PowerShell: `.venv\\Scripts\\Activate.ps1`  
Linux/macOS: `source .venv/bin/activate`

No external packages need to be installed. `requirements.txt` is included for setup documentation.

## Usage
Add an expense:
```bash
python main.py add --title "Lunch" --amount 120.50 --category Food
```
Add with a date:
```bash
python main.py add --title "Bus fare" --amount 35 --category Travel --date 2026-11-30
```
List expenses:
```bash
python main.py list
```
Show summary:
```bash
python main.py summary
```
Delete an expense:
```bash
python main.py delete --id 1
```
Use a custom data file:
```bash
python main.py --data-file my_data/expenses.json list
```

Default data file: `data/expenses.json` (created automatically on first save).

## Run tests
```bash
python -m unittest discover -s tests -v
```

## Validation and error handling
- Title cannot be blank and must be 80 characters or fewer.
- Amount must be a finite positive number.
- Category must be Food, Travel, Shopping, Bills, Health, Education, or Other.
- Date must use `YYYY-MM-DD`; if omitted, today's date is used.
- Missing expense IDs and invalid storage data produce clear errors.
- JSON writes use a temporary file followed by replacement to reduce partial-write risk.

## Data and privacy
Data stays in a local JSON file. The app does not connect to banks or online services. `.gitignore` excludes local expense JSON files so personal records are not accidentally committed.

## Learning outcomes
Modular Python, functions, classes, dataclasses, validation, custom exceptions, JSON file handling, command-line arguments, logging, unit testing, and documentation.

Educational project; not a financial service or accounting replacement.
