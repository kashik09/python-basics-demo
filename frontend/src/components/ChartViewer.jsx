import { useState } from 'react';
import { getGithubStarsChart, getPopulationChart } from '../api';

function ChartViewer() {
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [chartImage, setChartImage] = useState(null);
  const [chartType, setChartType] = useState(null);
  const [username, setUsername] = useState('python');

  const fetchGithubChart = async () => {
    setLoading(true);
    setError(null);
    setChartType('github');
    try {
      const result = await getGithubStarsChart(username);
      setChartImage(result.image);
    } catch (err) {
      setError(err.message);
      setChartImage(null);
    }
    setLoading(false);
  };

  const fetchPopulationChart = async () => {
    setLoading(true);
    setError(null);
    setChartType('population');
    try {
      const result = await getPopulationChart();
      setChartImage(result.image);
    } catch (err) {
      setError(err.message);
      setChartImage(null);
    }
    setLoading(false);
  };

  return (
    <div className="card">
      <h2>Chart Generator</h2>
      <p style={{ color: '#888', marginBottom: '20px' }}>
        Demonstrates using <code>matplotlib</code> to create data visualizations
      </p>

      <div style={{ marginBottom: '30px' }}>
        <h3 style={{ color: '#00ff88', marginBottom: '15px' }}>GitHub Stars Chart</h3>
        <div className="form-row">
          <div className="form-group">
            <label>GitHub Username</label>
            <input
              type="text"
              value={username}
              onChange={e => setUsername(e.target.value)}
              placeholder="Enter username"
            />
          </div>
        </div>
        <button
          className="btn-primary"
          onClick={fetchGithubChart}
          disabled={loading}
        >
          {loading && chartType === 'github' ? 'Generating...' : 'Generate GitHub Stars Chart'}
        </button>
      </div>

      <div style={{ marginBottom: '30px' }}>
        <h3 style={{ color: '#00ff88', marginBottom: '15px' }}>Population Comparison</h3>
        <p style={{ color: '#888', marginBottom: '15px' }}>
          Compare populations of African countries (Kenya, Nigeria, Egypt, South Africa, Ethiopia)
        </p>
        <button
          className="btn-primary"
          onClick={fetchPopulationChart}
          disabled={loading}
        >
          {loading && chartType === 'population' ? 'Generating...' : 'Generate Population Chart'}
        </button>
      </div>

      {error && <div className="error">{error}</div>}

      {chartImage && (
        <div className="chart-container">
          <img
            src={`data:image/png;base64,${chartImage}`}
            alt={chartType === 'github' ? 'GitHub Stars Chart' : 'Population Chart'}
          />
        </div>
      )}
    </div>
  );
}

export default ChartViewer;
