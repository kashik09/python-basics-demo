// ApiExplorer.jsx - Main API explorer page
// Shows how to use the 'requests' library through our Python backend

import { useState } from 'react';

// Import the smaller card components
import JokeCard from '../api/JokeCard';
import GithubCard from '../api/GithubCard';
import CountryCard from '../api/CountryCard';
import QuoteCard from '../api/QuoteCard';

function ApiExplorer() {
  // Which tab is currently active
  const [activeTab, setActiveTab] = useState('joke');

  return (
    <div className="card">
      <h2>API Explorer</h2>
      <p style={{ color: '#64748b', marginBottom: '20px' }}>
        This shows how Python's <code>requests</code> library fetches data from the internet
      </p>

      {/* Tab buttons */}
      <div className="tabs">
        <button
          className={activeTab === 'joke' ? 'active' : ''}
          onClick={() => setActiveTab('joke')}
        >
          Jokes
        </button>
        <button
          className={activeTab === 'github' ? 'active' : ''}
          onClick={() => setActiveTab('github')}
        >
          GitHub
        </button>
        <button
          className={activeTab === 'country' ? 'active' : ''}
          onClick={() => setActiveTab('country')}
        >
          Countries
        </button>
        <button
          className={activeTab === 'quote' ? 'active' : ''}
          onClick={() => setActiveTab('quote')}
        >
          Quotes
        </button>
      </div>

      {/* Show the active tab's content */}
      {activeTab === 'joke' && <JokeCard />}
      {activeTab === 'github' && <GithubCard />}
      {activeTab === 'country' && <CountryCard />}
      {activeTab === 'quote' && <QuoteCard />}
    </div>
  );
}

export default ApiExplorer;
