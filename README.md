# Python Tasks Demo

A full-stack application demonstrating Python functions, modules, and external libraries with a React frontend.

## Features

- **Task 1: Functions** - Math operations with various argument types
- **Task 2: Modules** - Code organization and import patterns
- **Task 3: Libraries** - External APIs (requests) and visualizations (matplotlib)
- **Full-Stack** - FastAPI backend + React frontend
- **Test Runner** - Browser-based testing of all features

## Quick Start

### Prerequisites

- Python 3.10+
- Node.js 18+
- npm

### Setup

```bash
# Clone and enter directory
cd python-tasks

# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# Install Python dependencies
pip install -r backend/requirements.txt

# Install frontend dependencies
cd frontend
npm install
cd ..
```

### Running

**Terminal 1 - Backend:**
```bash
source venv/bin/activate
cd backend
uvicorn main:app --reload
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

Open http://localhost:5173 in your browser.

## Project Structure

```
python-tasks/
├── task1_functions/        # Functions demo
│   └── math_functions.py   # math_operations, calculate_average, compare_numbers
├── task2_modules/          # Modules demo
│   ├── math_operations.py  # Single module approach
│   ├── main.py             # Import methods demo
│   └── operations/         # Package approach
│       ├── __init__.py
│       ├── addition.py
│       ├── subtraction.py
│       ├── multiplication.py
│       └── division.py
├── task3_libraries/        # External libraries demo
│   ├── plotting_example.py # matplotlib charts
│   └── combined_example.py # requests + matplotlib
├── backend/                # FastAPI server
│   ├── main.py             # API endpoints
│   └── requirements.txt
├── frontend/               # React app
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── components/
│   │       ├── pages/      # Main page components
│   │       ├── calculator/ # Calculator sub-components
│   │       ├── api/        # API display components
│   │       └── common/     # Reusable components
│   └── package.json
├── tests/                  # Python unit tests
└── docs/                   # Documentation
    └── EXPLANATION.md      # Detailed explanations
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/calculate` | Math operations on two numbers |
| POST | `/api/average` | Average of number list |
| POST | `/api/compare` | Compare two numbers |
| GET | `/api/joke` | Random joke |
| GET | `/api/github/{username}` | GitHub user info |
| GET | `/api/country/{name}` | Country information |
| GET | `/api/quote` | Random quote |
| GET | `/api/chart/github-stars/{username}` | GitHub stars chart (PNG) |
| GET | `/api/chart/population` | African population chart (PNG) |

## Python Concepts Covered

### Task 1: Functions
- Function definition (`def`)
- Docstrings (`"""documentation"""`)
- Positional arguments
- Default arguments
- Keyword arguments
- Variable arguments (`*args`)
- Return values

### Task 2: Modules
- `import module`
- `from module import function`
- `from package import module`
- `import module as alias`
- Package structure (`__init__.py`)

### Task 3: Libraries
- Installing packages (`pip install`)
- HTTP requests (`requests`)
- JSON parsing
- Data visualization (`matplotlib`)
- Error handling

## Running Tests

### Python Tests
```bash
source venv/bin/activate
cd tests
python -m pytest -v
```

### Browser Tests
Click "Run Tests" tab in the web interface.

## Running Python Scripts Directly

```bash
source venv/bin/activate

# Task 1: Functions
python3 task1_functions/math_functions.py

# Task 2: Modules
cd task2_modules && python3 main.py && cd ..

# Task 3: Libraries
cd task3_libraries
python3 plotting_example.py   # Generate charts
python3 combined_example.py   # API + charts
```

## Tech Stack

- **Backend:** Python 3.12, FastAPI, Uvicorn
- **Frontend:** React 18, Vite
- **Libraries:** requests, matplotlib, pydantic
- **Styling:** Custom CSS (Tailwind-inspired, Ubuntu font)

## Documentation

See `docs/EXPLANATION.md` for detailed explanations of:
- All Python concepts used
- How the frontend and backend connect
- Step-by-step code walkthroughs
- Common errors and solutions

## Development

### Adding a New Endpoint

1. Add function in `task1_functions/` or `task2_modules/`
2. Create endpoint in `backend/main.py`
3. Add UI component in `frontend/src/components/`
4. Add test in `tests/`

### API Documentation

Start the backend and visit: http://localhost:8000/docs

## License

MIT
