import { useState } from 'react';
import Calculator from './components/pages/Calculator';
import ApiExplorer from './components/pages/ApiExplorer';
import ChartViewer from './components/pages/ChartViewer';
import TestRunner from './components/pages/TestRunner';

const TASKS = {
  calculator: {
    title: 'Task 1 & 2: Functions & Modules',
    description: 'Learn to create, modify, and use Python functions with docstrings, default arguments, keyword arguments, and organize code into reusable modules.',
    concepts: ['def functions', 'docstrings', 'default args', 'keyword args', '*args', 'import modules']
  },
  api: {
    title: 'Task 3: External Libraries (requests)',
    description: 'Use the requests library to fetch data from public APIs like GitHub, REST Countries, and quote services.',
    concepts: ['pip install', 'requests.get()', 'JSON parsing', 'error handling', 'API calls']
  },
  charts: {
    title: 'Task 3: Data Visualization (matplotlib)',
    description: 'Use matplotlib to create charts and graphs from data, demonstrating how external libraries extend Python\'s capabilities.',
    concepts: ['matplotlib.pyplot', 'bar charts', 'data visualization', 'figure/axes', 'savefig()']
  },
  tests: {
    title: 'Test Runner',
    description: 'Run automated tests to check if all the Python backend functions are working correctly.',
    concepts: ['testing', 'assertions', 'API testing', 'validation']
  }
};

function App() {
  const [activeTab, setActiveTab] = useState('calculator');
  const currentTask = TASKS[activeTab];

  return (
    <div className="app">
      <header>
        <h1>Python Tasks Demo</h1>
        <p>Functions, Modules & Libraries - Full Stack Edition</p>
      </header>

      <nav className="nav">
        <button
          className={activeTab === 'calculator' ? 'active' : ''}
          onClick={() => setActiveTab('calculator')}
        >
          Task 1 & 2: Calculator
        </button>
        <button
          className={activeTab === 'api' ? 'active' : ''}
          onClick={() => setActiveTab('api')}
        >
          Task 3: APIs
        </button>
        <button
          className={activeTab === 'charts' ? 'active' : ''}
          onClick={() => setActiveTab('charts')}
        >
          Task 3: Charts
        </button>
        <button
          className={activeTab === 'tests' ? 'active' : ''}
          onClick={() => setActiveTab('tests')}
        >
          Run Tests
        </button>
      </nav>

      {/* Task Description Card */}
      <div className="card task-info">
        <h2>{currentTask.title}</h2>
        <p style={{ color: '#64748b', marginBottom: '15px', lineHeight: '1.6' }}>
          {currentTask.description}
        </p>
        <div style={{ display: 'flex', flexWrap: 'wrap', gap: '8px' }}>
          {currentTask.concepts.map((concept, i) => (
            <span key={i} className="concept-tag">{concept}</span>
          ))}
        </div>
      </div>

      {activeTab === 'calculator' && <Calculator />}
      {activeTab === 'api' && <ApiExplorer />}
      {activeTab === 'charts' && <ChartViewer />}
      {activeTab === 'tests' && <TestRunner />}

      <footer style={{ textAlign: 'center', padding: '30px', color: '#94a3b8', marginTop: '30px' }}>
        <p>Built with Python (FastAPI) + React (Vite)</p>
      </footer>
    </div>
  );
}

export default App;
