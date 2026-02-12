// TestRunner.jsx - Run tests in the browser!
// Click buttons to test if everything works

import { useState } from 'react';
import Button from './common/Button';

function TestRunner() {
  const [results, setResults] = useState([]);
  const [running, setRunning] = useState(false);

  // Add a test result
  function addResult(name, passed, message) {
    setResults(prev => [...prev, { name, passed, message }]);
  }

  // Clear all results
  function clearResults() {
    setResults([]);
  }

  // Run all tests
  async function runAllTests() {
    setRunning(true);
    clearResults();

    // Test 1: Math Operations
    try {
      const response = await fetch('http://localhost:8000/api/calculate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ a: 10, b: 5, power_exp: 2, include_advanced: true })
      });
      const data = await response.json();

      if (data.result.sum === 15 && data.result.product === 50) {
        addResult('Math Operations', true, 'Sum=15, Product=50 ✓');
      } else {
        addResult('Math Operations', false, 'Wrong results');
      }
    } catch (err) {
      addResult('Math Operations', false, 'Could not connect');
    }

    // Test 2: Average Calculation
    try {
      const response = await fetch('http://localhost:8000/api/average', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ numbers: [10, 20, 30], precision: 2 })
      });
      const data = await response.json();

      if (data.result === 20) {
        addResult('Average Calculation', true, 'Average of [10,20,30] = 20 ✓');
      } else {
        addResult('Average Calculation', false, `Expected 20, got ${data.result}`);
      }
    } catch (err) {
      addResult('Average Calculation', false, 'Could not connect');
    }

    // Test 3: Compare Numbers
    try {
      const response = await fetch('http://localhost:8000/api/compare', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ a: 10, b: 5 })
      });
      const data = await response.json();

      if (data.result.includes('greater')) {
        addResult('Compare Numbers', true, '10 > 5 ✓');
      } else {
        addResult('Compare Numbers', false, 'Wrong comparison');
      }
    } catch (err) {
      addResult('Compare Numbers', false, 'Could not connect');
    }

    // Test 4: Fetch Joke API
    try {
      const response = await fetch('http://localhost:8000/api/joke');
      const data = await response.json();

      if (data.data && data.data.setup) {
        addResult('Joke API', true, 'Got a joke ✓');
      } else {
        addResult('Joke API', false, 'No joke returned');
      }
    } catch (err) {
      addResult('Joke API', false, 'Could not connect');
    }

    // Test 5: GitHub API
    try {
      const response = await fetch('http://localhost:8000/api/github/torvalds');
      const data = await response.json();

      if (data.data && data.data.login === 'torvalds') {
        addResult('GitHub API', true, `Found user: ${data.data.name} ✓`);
      } else {
        addResult('GitHub API', false, 'User not found');
      }
    } catch (err) {
      addResult('GitHub API', false, 'Could not connect');
    }

    // Test 6: Country API
    try {
      const response = await fetch('http://localhost:8000/api/country/kenya');
      const data = await response.json();

      if (data.data && data.data.name === 'Kenya') {
        addResult('Country API', true, `Found: ${data.data.name}, Capital: ${data.data.capital} ✓`);
      } else {
        addResult('Country API', false, 'Country not found');
      }
    } catch (err) {
      addResult('Country API', false, 'Could not connect');
    }

    // Test 7: Quote API
    try {
      const response = await fetch('http://localhost:8000/api/quote');
      const data = await response.json();

      if (data.data && data.data.quote) {
        addResult('Quote API', true, `Got quote by: ${data.data.author} ✓`);
      } else {
        addResult('Quote API', false, 'No quote returned');
      }
    } catch (err) {
      addResult('Quote API', false, 'Could not connect');
    }

    // Test 8: Chart Generation
    try {
      const response = await fetch('http://localhost:8000/api/chart/population');
      const data = await response.json();

      if (data.image && data.image.length > 100) {
        addResult('Chart Generation', true, 'Population chart created ✓');
      } else {
        addResult('Chart Generation', false, 'No chart returned');
      }
    } catch (err) {
      addResult('Chart Generation', false, 'Could not connect');
    }

    setRunning(false);
  }

  // Count passed/failed
  const passed = results.filter(r => r.passed).length;
  const failed = results.filter(r => !r.passed).length;

  return (
    <div className="card">
      <h2>Test Runner</h2>
      <p style={{ color: '#64748b', marginBottom: '20px' }}>
        Click the button to test if all features are working
      </p>

      <Button onClick={runAllTests} disabled={running}>
        {running ? 'Running Tests...' : 'Run All Tests'}
      </Button>

      {results.length > 0 && (
        <div className="results" style={{ marginTop: '20px' }}>
          {/* Summary */}
          <div style={{
            marginBottom: '16px',
            padding: '12px',
            background: failed === 0 ? '#ecfdf5' : '#fef2f2',
            borderRadius: '8px',
            border: `1px solid ${failed === 0 ? '#a7f3d0' : '#fecaca'}`
          }}>
            <strong style={{ color: failed === 0 ? '#047857' : '#dc2626' }}>
              {passed} passed, {failed} failed
            </strong>
          </div>

          {/* Individual results */}
          {results.map((result, index) => (
            <div
              key={index}
              style={{
                display: 'flex',
                justifyContent: 'space-between',
                alignItems: 'center',
                padding: '12px',
                marginBottom: '8px',
                background: result.passed ? '#f0fdf4' : '#fef2f2',
                borderRadius: '8px',
                border: `1px solid ${result.passed ? '#bbf7d0' : '#fecaca'}`
              }}
            >
              <div>
                <strong style={{ color: result.passed ? '#166534' : '#991b1b' }}>
                  {result.passed ? '✓' : '✗'} {result.name}
                </strong>
                <p style={{
                  fontSize: '0.875rem',
                  color: '#64748b',
                  marginTop: '4px'
                }}>
                  {result.message}
                </p>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default TestRunner;
