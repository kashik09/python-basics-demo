# Python Tasks - Complete Explanation Guide

> **Note:** This document was generated with AI assistance (Claude) and reviewed for accuracy.

This document explains every concept, file, and feature in this project. It's written for beginners learning Python and full-stack development.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Task 1: Functions](#task-1-functions)
3. [Task 2: Modules](#task-2-modules)
4. [Task 3: External Libraries](#task-3-external-libraries)
5. [Backend (FastAPI)](#backend-fastapi)
6. [Frontend (React)](#frontend-react)
7. [Key Python Concepts](#key-python-concepts)
8. [How Everything Connects](#how-everything-connects)

---

## Project Overview

This project demonstrates three core Python concepts through a full-stack web application:

```
python-tasks/
├── task1_functions/     # Python functions (def, args, kwargs)
├── task2_modules/       # Code organization (import, packages)
├── task3_libraries/     # External libraries (requests, matplotlib)
├── backend/             # FastAPI server (REST API)
├── frontend/            # React web interface
├── tests/               # Unit tests
└── docs/                # Documentation (you are here)
```

---

## Task 1: Functions

**File:** `task1_functions/math_functions.py`

### What is a Function?

A function is a reusable block of code that performs a specific task.

```python
def function_name(parameters):
    """Docstring explains what the function does."""
    # Code here
    return result
```

### Functions in This Project

#### 1. `math_operations(a, b, power_exp=2, include_advanced=False)`

Performs math operations on two numbers.

```python
def math_operations(a, b, power_exp=2, include_advanced=False):
    """
    Perform math operations on two numbers.

    Args:
        a (float): The first number.
        b (float): The second number.
        power_exp (int, optional): Exponent for power operation. Defaults to 2.
        include_advanced (bool, optional): Include modulo and floor division.

    Returns:
        dict: A dictionary containing operation results.
    """
```

**Concepts demonstrated:**
- **Positional arguments:** `a` and `b` must be provided
- **Default arguments:** `power_exp=2` has a default value
- **Keyword arguments:** `include_advanced=False` can be passed by name
- **Docstrings:** Triple-quoted strings that document the function

**Usage examples:**
```python
# Basic call
math_operations(10, 5)
# Returns: {'sum': 15, 'difference': 5, 'product': 50, 'division': 2.0, 'power': 100}

# Using keyword arguments (order doesn't matter)
math_operations(b=5, a=10)

# Overriding defaults
math_operations(10, 5, power_exp=3)  # 10^3 = 1000

# Including advanced operations
math_operations(10, 5, include_advanced=True)
# Also returns: 'modulo': 0, 'floor_div': 2
```

#### 2. `calculate_average(*numbers, precision=2)`

Calculates the average of any number of values.

```python
def calculate_average(*numbers, precision=2):
    """Calculate the average of any number of values."""
```

**Concepts demonstrated:**
- **`*args` (variable arguments):** Accepts any number of positional arguments
- The `*` unpacks arguments into a tuple

**Usage examples:**
```python
calculate_average(10, 20, 30)           # Returns: 20.0
calculate_average(1, 2, 3, 4, 5, 6, 7)  # Returns: 4.0
calculate_average(10, 20, precision=0)  # Returns: 15.0 (no decimals)
```

#### 3. `compare_numbers(a, b)`

Compares two numbers and returns their relationship.

```python
def compare_numbers(a, b):
    """Compare two numbers and return their relationship."""
    if a > b:
        return f"{a} is greater than {b}"
    elif a < b:
        return f"{a} is less than {b}"
    else:
        return f"{a} is equal to {b}"
```

**Concepts demonstrated:**
- **f-strings:** `f"{a} is greater than {b}"` - formatted string literals
- **Conditional logic:** if/elif/else statements

---

## Task 2: Modules

**Directory:** `task2_modules/`

### What is a Module?

A module is a Python file (`.py`) containing code you can import and reuse.

### What is a Package?

A package is a directory containing multiple modules and an `__init__.py` file.

### File Structure

```
task2_modules/
├── math_operations.py      # Single module with all functions
├── main.py                 # Demonstrates different import methods
└── operations/             # Package (directory with modules)
    ├── __init__.py         # Makes this directory a package
    ├── addition.py         # Addition functions
    ├── subtraction.py      # Subtraction functions
    ├── multiplication.py   # Multiplication functions
    └── division.py         # Division functions
```

### Import Methods Demonstrated

#### Method 1: Import Entire Module
```python
import math_operations

# Must use module name as prefix
result = math_operations.add(10, 5)
```

#### Method 2: Import Specific Functions
```python
from math_operations import maximum, minimum

# Use directly without prefix
result = maximum(3, 7, 2, 9, 5)
```

#### Method 3: Import from Package
```python
from operations import add, subtract, multiply, divide

# Functions available directly
result = add(20, 8)
```

#### Method 4: Import with Alias
```python
from operations import multiplication as mult

# Use the alias
result = mult.square(7)
```

#### Method 5: Import from Submodule
```python
from operations.division import percentage, divmod_result

# Use functions from specific submodule
result = percentage(25, 200)  # Returns: 12.5
```

### The `__init__.py` File

This file makes a directory into a Python package. It can:
- Be empty (just marks it as a package)
- Import and expose functions from submodules

Example `operations/__init__.py`:
```python
# Re-export functions so they can be imported from the package directly
from .addition import add, increment
from .subtraction import subtract, decrement
from .multiplication import multiply, square, cube
from .division import divide, percentage
```

### Why Use Modules?

| Benefit | Description |
|---------|-------------|
| Reusability | Write once, import anywhere |
| Organization | Group related functions logically |
| Maintainability | Easier to find, update, and debug |
| Namespace | Avoid naming conflicts |
| Collaboration | Team members can work on different modules |
| Testing | Test individual modules in isolation |

---

## Task 3: External Libraries

**Directory:** `task3_libraries/`

### What are External Libraries?

Libraries are pre-written code packages that extend Python's capabilities. You install them using `pip`.

### Libraries Used in This Project

#### 1. requests

Makes HTTP requests to fetch data from the internet.

```bash
pip install requests
```

```python
import requests

# GET request (fetch data)
response = requests.get("https://api.github.com/users/torvalds")
data = response.json()  # Parse JSON response
print(data["name"])     # Linus Torvalds

# Check if request was successful
if response.status_code == 200:
    print("Success!")
```

**APIs used in this project:**
- GitHub API (`api.github.com`)
- REST Countries API (`restcountries.com`)
- Jokes API (`official-joke-api.appspot.com`)
- ZenQuotes API (`zenquotes.io`)

#### 2. matplotlib

Creates charts and visualizations.

```bash
pip install matplotlib
```

```python
import matplotlib.pyplot as plt

# Create a bar chart
names = ["Kenya", "Nigeria", "Egypt"]
populations = [54, 211, 102]

plt.bar(names, populations)
plt.title("African Countries Population")
plt.xlabel("Country")
plt.ylabel("Population (millions)")
plt.savefig("chart.png")  # Save to file
plt.show()                 # Display on screen
```

#### 3. FastAPI

Modern web framework for building APIs.

```bash
pip install fastapi uvicorn
```

```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def say_hello():
    return {"message": "Hello, World!"}

# Run with: uvicorn main:app --reload
```

---

## Backend (FastAPI)

**File:** `backend/main.py`

### What is an API?

API (Application Programming Interface) is a way for programs to communicate with each other. Our backend provides a REST API that the frontend uses.

### API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/calculate` | Perform math operations |
| POST | `/api/average` | Calculate average of numbers |
| POST | `/api/compare` | Compare two numbers |
| GET | `/api/joke` | Fetch random joke |
| GET | `/api/github/{username}` | Get GitHub user info |
| GET | `/api/country/{name}` | Get country info |
| GET | `/api/quote` | Get random quote |
| GET | `/api/chart/github-stars/{username}` | Generate stars chart |
| GET | `/api/chart/population` | Generate population chart |

### Request Models (Pydantic)

FastAPI uses Pydantic to validate incoming data:

```python
from pydantic import BaseModel

class CalculateRequest(BaseModel):
    a: float              # Required
    b: float              # Required
    power_exp: int = 2    # Optional, defaults to 2
    include_advanced: bool = False  # Optional
```

### CORS (Cross-Origin Resource Sharing)

CORS allows the frontend (localhost:5173) to call the backend (localhost:8000):

```python
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Running the Backend

```bash
cd backend
source ../venv/bin/activate  # Activate virtual environment
uvicorn main:app --reload    # Start server on port 8000
```

---

## Frontend (React)

**Directory:** `frontend/`

### Project Structure

```
frontend/src/
├── main.jsx                    # Entry point
├── App.jsx                     # Main app with navigation
├── App.css                     # All styles
└── components/
    ├── pages/                  # Main page components
    │   ├── Calculator.jsx      # Math operations UI
    │   ├── ApiExplorer.jsx     # API testing UI
    │   ├── ChartViewer.jsx     # Chart display UI
    │   └── TestRunner.jsx      # Test runner UI
    ├── calculator/             # Calculator sub-components
    │   ├── MathForm.jsx        # Number input form
    │   ├── ResultCard.jsx      # Single result display
    │   └── ResultsDisplay.jsx  # All results container
    ├── api/                    # API sub-components
    │   ├── JokeCard.jsx        # Joke display
    │   ├── GithubCard.jsx      # GitHub user display
    │   ├── CountryCard.jsx     # Country info display
    │   └── QuoteCard.jsx       # Quote display
    └── common/                 # Reusable components
        ├── Button.jsx          # Styled button
        └── ErrorMessage.jsx    # Error display
```

### Key React Concepts Used

#### 1. useState Hook

Manages component state (data that can change):

```jsx
const [numberA, setNumberA] = useState('10');

// To update:
setNumberA('20');
```

#### 2. Fetch API

Makes HTTP requests to the backend:

```jsx
async function fetchData() {
  const response = await fetch('http://localhost:8000/api/joke');
  const data = await response.json();
  setJoke(data.data);
}
```

#### 3. Conditional Rendering

Show different content based on state:

```jsx
{loading && <p>Loading...</p>}
{error && <ErrorMessage message={error} />}
{data && <ResultsDisplay results={data} />}
```

#### 4. Component Props

Pass data to child components:

```jsx
// Parent
<ResultCard label="Sum" value={results.sum} />

// Child (ResultCard.jsx)
function ResultCard({ label, value }) {
  return (
    <div className="result-item">
      <div className="label">{label}</div>
      <div className="value">{value}</div>
    </div>
  );
}
```

### Running the Frontend

```bash
cd frontend
npm install    # Install dependencies (first time only)
npm run dev    # Start dev server on port 5173
```

---

## Key Python Concepts

### Docstrings

Documentation strings that describe what code does:

```python
def my_function(x):
    """Return the maximum of the given values.

    This docstring appears when you:
    - Type help(my_function)
    - Hover over the function in an IDE
    - Generate documentation

    Args:
        x: The input value

    Returns:
        The processed result
    """
    return x * 2
```

### Virtual Environments

Isolated Python environments for each project:

```bash
# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows

# Install packages (only affects this environment)
pip install requests matplotlib fastapi

# Deactivate when done
deactivate
```

### f-strings (Formatted String Literals)

Easy way to embed variables in strings:

```python
name = "Alice"
age = 25

# Old way
print("Hello, " + name + "! You are " + str(age) + " years old.")

# f-string way
print(f"Hello, {name}! You are {age} years old.")

# With expressions
print(f"Next year you'll be {age + 1}")
```

### Dictionary Operations

Dictionaries store key-value pairs:

```python
results = {
    'sum': 15,
    'difference': 5,
    'product': 50
}

# Access values
results['sum']       # 15
results.get('sum')   # 15 (safer, returns None if key missing)

# Iterate
for key, value in results.items():
    print(f"{key}: {value}")
```

### Exception Handling

Handle errors gracefully:

```python
try:
    result = 10 / 0  # This will fail
except ZeroDivisionError:
    print("Cannot divide by zero!")
except Exception as e:
    print(f"Something went wrong: {e}")
finally:
    print("This always runs")
```

---

## How Everything Connects

```
┌─────────────────────────────────────────────────────────────┐
│                        USER BROWSER                          │
│                    (http://localhost:5173)                   │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ User clicks button
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    REACT FRONTEND                            │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐         │
│  │ Calculator  │  │ ApiExplorer │  │ ChartViewer │         │
│  └─────────────┘  └─────────────┘  └─────────────┘         │
│                                                              │
│  fetch('http://localhost:8000/api/calculate', {...})        │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ HTTP Request (JSON)
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    FASTAPI BACKEND                           │
│                  (http://localhost:8000)                     │
│                                                              │
│  @app.post("/api/calculate")                                │
│  def calculate(req: CalculateRequest):                      │
│      result = math_operations(req.a, req.b, ...)           │
│      return {"success": True, "result": result}             │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ Function call
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    PYTHON MODULES                            │
│                                                              │
│  task1_functions/math_functions.py                          │
│      def math_operations(a, b, ...):                        │
│          return {'sum': a + b, 'difference': a - b, ...}   │
│                                                              │
│  task2_modules/operations/                                   │
│      addition.py, subtraction.py, etc.                      │
└─────────────────────────────────────────────────────────────┘
                              │
                              │ For external APIs
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    EXTERNAL APIS                             │
│                                                              │
│  • api.github.com          (GitHub data)                    │
│  • restcountries.com       (Country info)                   │
│  • zenquotes.io            (Quotes)                         │
│  • official-joke-api       (Jokes)                          │
└─────────────────────────────────────────────────────────────┘
```

### Flow Example: Calculating Math Operations

1. User enters numbers (10, 5) in the Calculator
2. User clicks "Calculate" button
3. React sends POST request to backend:
   ```json
   {"a": 10, "b": 5, "power_exp": 2, "include_advanced": false}
   ```
4. FastAPI receives request, validates data
5. FastAPI calls `math_operations(10, 5, 2, False)`
6. Function returns results dictionary
7. FastAPI sends JSON response:
   ```json
   {"success": true, "result": {"sum": 15, "difference": 5, ...}}
   ```
8. React receives response, updates state
9. UI re-renders to show results

---

## Running Everything

### Terminal 1: Backend
```bash
cd python-tasks
source venv/bin/activate
cd backend
uvicorn main:app --reload
```

### Terminal 2: Frontend
```bash
cd python-tasks/frontend
npm run dev
```

### Open Browser
Navigate to: http://localhost:5173

---

## Common Errors and Solutions

| Error | Cause | Solution |
|-------|-------|----------|
| "Failed to fetch" | Backend not running | Start backend with `uvicorn` |
| "Address already in use" | Port 8000 occupied | Kill process or use different port |
| "Module not found" | Module not installed | Run `pip install <module>` |
| "CORS error" | Frontend origin not allowed | Check CORS config in backend |
| "Cannot read property" | Data not loaded yet | Add null checks or loading states |

---

## Next Steps for Learning

1. **Add new math functions** - Practice writing functions
2. **Create new API endpoints** - Practice FastAPI
3. **Add new UI components** - Practice React
4. **Write more tests** - Practice testing
5. **Deploy to the cloud** - Practice deployment

Happy coding!
