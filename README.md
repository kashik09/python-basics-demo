# Python Tasks: Functions, Modules, and Libraries

This project demonstrates core Python concepts through practical examples.

## Setup

Modern Linux distros require virtual environments (PEP 668):

```bash
cd ~/moringa/module4/python/python-tasks

# Create virtual environment (one time)
python3 -m venv venv

# Activate it (every new terminal session)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

To deactivate when done: `deactivate`

## Task 1: Functions

Learn how to create, modify, and use functions in Python.

**Key Concepts:**
- Function definition with `def`
- Docstrings for documentation
- Return values (single and multiple)
- Default arguments
- Keyword arguments
- Variable arguments (`*args`)

**Run:**
```bash
python3 task1_functions/math_functions.py
```

## Task 2: Modules

Learn how to create and organize code into modules.

**Key Concepts:**
- Creating modules (single `.py` files)
- Creating packages (directories with `__init__.py`)
- Import statements (`import`, `from...import`, aliases)
- Module organization patterns

**Run:**
```bash
cd task2_modules
python3 main.py
```

**Structure:**
```
task2_modules/
├── math_operations.py    # Single module (all functions in one file)
├── main.py               # Demo script showing all import methods
└── operations/           # Package (refactored into multiple modules)
    ├── __init__.py
    ├── addition.py
    ├── subtraction.py
    ├── multiplication.py
    └── division.py
```

## Task 3: Libraries

Learn how to use external libraries to extend Python's capabilities.

**Libraries Used:**
- `requests` - HTTP requests and API calls
- `matplotlib` - Data visualization and plotting

**Run:**
```bash
cd task3_libraries
python3 api_example.py       # Fetch data from public APIs
python3 plotting_example.py  # Generate various chart types
python3 combined_example.py  # Fetch API data and visualize it
```

**Generated files:**
- `*.png` - Chart images saved by plotting scripts

## Project Structure

```
python-tasks/
├── README.md
├── requirements.txt
├── task1_functions/
│   └── math_functions.py
├── task2_modules/
│   ├── main.py
│   ├── math_operations.py
│   └── operations/
└── task3_libraries/
    ├── api_example.py
    ├── plotting_example.py
    └── combined_example.py
```
