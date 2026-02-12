// Calculator.jsx - Main calculator page
// This shows how to use Python functions from React

import { useState } from 'react';

// Import smaller components
import MathForm from '../calculator/MathForm';
import ResultsDisplay from '../calculator/ResultsDisplay';
import Button from '../common/Button';
import ErrorMessage from '../common/ErrorMessage';

function Calculator() {
  // ===== STATE VARIABLES =====
  // These store the data for our calculator

  // Numbers the user enters
  const [numberA, setNumberA] = useState('10');
  const [numberB, setNumberB] = useState('5');

  // Power exponent (default is 2, meaning squared)
  const [powerExp, setPowerExp] = useState('2');

  // Checkbox for advanced operations
  const [showAdvanced, setShowAdvanced] = useState(false);

  // Results from the API
  const [results, setResults] = useState(null);

  // Loading states (separate for each button)
  const [loadingCalc, setLoadingCalc] = useState(false);
  const [loadingAvg, setLoadingAvg] = useState(false);
  const [loadingCompare, setLoadingCompare] = useState(false);
  const [error, setError] = useState(null);

  // Average calculator state
  const [numberList, setNumberList] = useState('10, 20, 30, 40, 50');
  const [average, setAverage] = useState(null);

  // Compare result
  const [compareResult, setCompareResult] = useState(null);


  // ===== API FUNCTIONS =====
  // These call our Python backend

  // Calculate math operations
  async function handleCalculate() {
    setLoadingCalc(true);
    setError(null);

    try {
      // Send request to our Python API
      const response = await fetch('http://localhost:8000/api/calculate', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          a: parseFloat(numberA),
          b: parseFloat(numberB),
          power_exp: parseInt(powerExp),
          include_advanced: showAdvanced
        })
      });

      const data = await response.json();

      if (response.ok) {
        setResults(data.result);
      } else {
        setError(data.detail || 'Something went wrong');
      }
    } catch (err) {
      setError('Could not connect to server');
    }

    setLoadingCalc(false);
  }

  // Calculate average
  async function handleAverage() {
    setLoadingAvg(true);
    setError(null);

    try {
      // Convert string "10, 20, 30" to array [10, 20, 30]
      const numbers = numberList.split(',').map(n => parseFloat(n.trim()));

      const response = await fetch('http://localhost:8000/api/average', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ numbers: numbers })
      });

      const data = await response.json();

      if (response.ok) {
        setAverage(data.result);
      } else {
        setError(data.detail || 'Something went wrong');
      }
    } catch (err) {
      setError('Could not connect to server');
    }

    setLoadingAvg(false);
  }

  // Compare two numbers
  async function handleCompare() {
    setLoadingCompare(true);
    setError(null);

    try {
      const response = await fetch('http://localhost:8000/api/compare', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          a: parseFloat(numberA),
          b: parseFloat(numberB)
        })
      });

      const data = await response.json();

      if (response.ok) {
        setCompareResult(data.result);
      } else {
        setError(data.detail || 'Something went wrong');
      }
    } catch (err) {
      setError('Could not connect to server');
    }

    setLoadingCompare(false);
  }


  // ===== RENDER THE PAGE =====
  return (
    <div>
      {/* Math Operations Card */}
      <div className="card">
        <h2>Math Operations</h2>

        {/* Number inputs */}
        <MathForm
          numberA={numberA}
          numberB={numberB}
          setNumberA={setNumberA}
          setNumberB={setNumberB}
        />

        {/* Power dropdown */}
        <div className="form-group">
          <label>Power Exponent</label>
          <select value={powerExp} onChange={(e) => setPowerExp(e.target.value)}>
            <option value="2">2 (Square)</option>
            <option value="3">3 (Cube)</option>
            <option value="4">4</option>
            <option value="5">5</option>
          </select>
        </div>

        {/* Advanced checkbox */}
        <div className="form-group checkbox-group">
          <input
            type="checkbox"
            id="advanced"
            checked={showAdvanced}
            onChange={(e) => {
              setShowAdvanced(e.target.checked);
              // Auto-calculate if we already have results and checking the box
              if (e.target.checked && results) {
                // Small delay to let state update first
                setTimeout(() => handleCalculate(), 50);
              }
            }}
          />
          <label htmlFor="advanced">Include advanced operations</label>
        </div>

        {/* Calculate button */}
        <Button onClick={handleCalculate} disabled={loadingCalc}>
          {loadingCalc ? 'Calculating...' : 'Calculate'}
        </Button>

        {/* Show error if any */}
        <ErrorMessage message={error} />

        {/* Show results */}
        <ResultsDisplay results={results} showAdvanced={showAdvanced} />
      </div>

      {/* Average Calculator Card */}
      <div className="card">
        <h2>Average Calculator</h2>
        <div className="form-group">
          <label>Numbers (comma separated)</label>
          <input
            type="text"
            value={numberList}
            onChange={(e) => setNumberList(e.target.value)}
            placeholder="10, 20, 30, 40, 50"
          />
        </div>
        <Button onClick={handleAverage} disabled={loadingAvg}>
          {loadingAvg ? 'Calculating...' : 'Calculate Average'}
        </Button>
        {average !== null && (
          <div className="results">
            <h3>Average: {average}</h3>
          </div>
        )}
      </div>

      {/* Compare Numbers Card */}
      <div className="card">
        <h2>Compare Numbers</h2>
        <p style={{ color: '#64748b', marginBottom: '12px' }}>
          Comparing: <strong>A = {numberA}</strong> and <strong>B = {numberB}</strong>
        </p>
        <Button onClick={handleCompare} disabled={loadingCompare}>
          {loadingCompare ? 'Comparing...' : 'Compare A and B'}
        </Button>
        {compareResult && (
          <div className="results">
            <h3>{compareResult}</h3>
          </div>
        )}
      </div>
    </div>
  );
}

export default Calculator;
