// ChartViewer.jsx - Shows charts from matplotlib
// Demonstrates how Python creates visualizations

import { useState } from 'react';
import Button from '../common/Button';
import ErrorMessage from '../common/ErrorMessage';

function ChartViewer() {
  // State variables
  const [username, setUsername] = useState('python');
  const [chartImage, setChartImage] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Fetch GitHub stars chart
  async function getGithubChart() {
    setLoading(true);
    setError(null);
    setChartImage(null);

    try {
      const response = await fetch(`http://localhost:8000/api/chart/github-stars/${username}`);
      const data = await response.json();

      if (response.ok) {
        setChartImage(data.image);
      } else {
        setError('Could not create chart');
      }
    } catch (err) {
      setError('Could not connect to server');
    }

    setLoading(false);
  }

  // Fetch population chart
  async function getPopulationChart() {
    setLoading(true);
    setError(null);
    setChartImage(null);

    try {
      const response = await fetch('http://localhost:8000/api/chart/population');
      const data = await response.json();

      if (response.ok) {
        setChartImage(data.image);
      } else {
        setError('Could not create chart');
      }
    } catch (err) {
      setError('Could not connect to server');
    }

    setLoading(false);
  }

  return (
    <div className="card">
      <h2>Chart Generator</h2>
      <p style={{ color: '#64748b', marginBottom: '20px' }}>
        Uses Python's <code>matplotlib</code> library to create charts
      </p>

      {/* GitHub Stars Chart Section */}
      <div style={{ marginBottom: '24px' }}>
        <h3 style={{ color: '#047857', marginBottom: '12px' }}>GitHub Stars Chart</h3>
        <div className="form-group">
          <label>GitHub Username</label>
          <input
            type="text"
            value={username}
            onChange={(e) => setUsername(e.target.value)}
            placeholder="Enter GitHub username"
          />
        </div>
        <Button onClick={getGithubChart} disabled={loading}>
          {loading ? 'Creating...' : 'Create GitHub Chart'}
        </Button>
      </div>

      {/* Population Chart Section */}
      <div style={{ marginBottom: '24px' }}>
        <h3 style={{ color: '#047857', marginBottom: '12px' }}>Population Chart</h3>
        <p style={{ color: '#64748b', marginBottom: '12px', fontSize: '0.875rem' }}>
          Compares populations of Kenya, Nigeria, Egypt, South Africa, Ethiopia
        </p>
        <Button onClick={getPopulationChart} disabled={loading}>
          {loading ? 'Creating...' : 'Create Population Chart'}
        </Button>
      </div>

      <ErrorMessage message={error} />

      {/* Display the chart image */}
      {chartImage && (
        <div className="chart-container">
          <img
            src={`data:image/png;base64,${chartImage}`}
            alt="Generated Chart"
          />
        </div>
      )}
    </div>
  );
}

export default ChartViewer;
