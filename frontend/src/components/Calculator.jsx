import { useState } from 'react';
import { calculate, calculateAverage, compareNumbers } from '../api';

function Calculator() {
  const [a, setA] = useState('10');
  const [b, setB] = useState('5');
  const [powerExp, setPowerExp] = useState('2');
  const [includeAdvanced, setIncludeAdvanced] = useState(false);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Average calculator
  const [numbers, setNumbers] = useState('10, 20, 30, 40, 50');
  const [avgResult, setAvgResult] = useState(null);

  // Compare
  const [compareResult, setCompareResult] = useState(null);

  const handleCalculate = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await calculate(
        parseFloat(a),
        parseFloat(b),
        parseInt(powerExp),
        includeAdvanced
      );
      setResult(data.result);
    } catch (err) {
      setError(err.message);
    }
    setLoading(false);
  };

  const handleAverage = async () => {
    setLoading(true);
    setError(null);
    try {
      const nums = numbers.split(',').map(n => parseFloat(n.trim())).filter(n => !isNaN(n));
      const data = await calculateAverage(nums);
      setAvgResult(data.result);
    } catch (err) {
      setError(err.message);
    }
    setLoading(false);
  };

  const handleCompare = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await compareNumbers(parseFloat(a), parseFloat(b));
      setCompareResult(data.result);
    } catch (err) {
      setError(err.message);
    }
    setLoading(false);
  };

  return (
    <div>
      <div className="card">
        <h2>Math Operations</h2>
        <div className="form-row">
          <div className="form-group">
            <label>Number A</label>
            <input
              type="number"
              value={a}
              onChange={e => setA(e.target.value)}
            />
          </div>
          <div className="form-group">
            <label>Number B</label>
            <input
              type="number"
              value={b}
              onChange={e => setB(e.target.value)}
            />
          </div>
          <div className="form-group">
            <label>Power Exponent</label>
            <select value={powerExp} onChange={e => setPowerExp(e.target.value)}>
              <option value="2">2 (Square)</option>
              <option value="3">3 (Cube)</option>
              <option value="4">4</option>
              <option value="5">5</option>
            </select>
          </div>
        </div>

        <div className="form-group checkbox-group">
          <input
            type="checkbox"
            id="advanced"
            checked={includeAdvanced}
            onChange={e => setIncludeAdvanced(e.target.checked)}
          />
          <label htmlFor="advanced">Include Advanced Operations (modulo, floor division)</label>
        </div>

        <button className="btn-primary" onClick={handleCalculate} disabled={loading}>
          {loading ? 'Calculating...' : 'Calculate'}
        </button>

        {error && <div className="error">{error}</div>}

        {result && (
          <div className="results">
            <h3>Results</h3>
            <div className="result-grid">
              <div className="result-item">
                <div className="label">Sum</div>
                <div className="value">{result.sum}</div>
              </div>
              <div className="result-item">
                <div className="label">Difference</div>
                <div className="value">{result.difference}</div>
              </div>
              <div className="result-item">
                <div className="label">Product</div>
                <div className="value">{result.product}</div>
              </div>
              <div className="result-item">
                <div className="label">Division</div>
                <div className="value">{result.division}</div>
              </div>
              <div className="result-item">
                <div className="label">Power ({a}^{powerExp})</div>
                <div className="value">{result.power}</div>
              </div>
              {includeAdvanced && (
                <>
                  <div className="result-item">
                    <div className="label">Modulo</div>
                    <div className="value">{result.modulo}</div>
                  </div>
                  <div className="result-item">
                    <div className="label">Floor Div</div>
                    <div className="value">{result.floor_div}</div>
                  </div>
                </>
              )}
            </div>
          </div>
        )}
      </div>

      <div className="card">
        <h2>Average Calculator</h2>
        <div className="form-group">
          <label>Numbers (comma separated)</label>
          <input
            type="text"
            value={numbers}
            onChange={e => setNumbers(e.target.value)}
            placeholder="10, 20, 30, 40, 50"
          />
        </div>
        <button className="btn-primary" onClick={handleAverage} disabled={loading}>
          Calculate Average
        </button>
        {avgResult !== null && (
          <div className="results">
            <h3>Average: <span style={{ color: '#00d9ff' }}>{avgResult}</span></h3>
          </div>
        )}
      </div>

      <div className="card">
        <h2>Compare Numbers</h2>
        <button className="btn-primary" onClick={handleCompare} disabled={loading}>
          Compare A and B
        </button>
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
