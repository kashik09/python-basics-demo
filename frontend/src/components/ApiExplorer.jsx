import { useState } from 'react';
import { getJoke, getGithubUser, getCountry, getQuote } from '../api';

function ApiExplorer() {
  const [activeTab, setActiveTab] = useState('joke');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);
  const [data, setData] = useState(null);

  // Inputs
  const [username, setUsername] = useState('torvalds');
  const [country, setCountry] = useState('kenya');

  const fetchJoke = async () => {
    setLoading(true);
    setError(null);
    try {
      const result = await getJoke();
      setData(result.data);
    } catch (err) {
      setError(err.message);
    }
    setLoading(false);
  };

  const fetchGithub = async () => {
    setLoading(true);
    setError(null);
    try {
      const result = await getGithubUser(username);
      setData(result.data);
    } catch (err) {
      setError(err.message);
    }
    setLoading(false);
  };

  const fetchCountry = async () => {
    setLoading(true);
    setError(null);
    try {
      const result = await getCountry(country);
      setData(result.data);
    } catch (err) {
      setError(err.message);
    }
    setLoading(false);
  };

  const fetchQuote = async () => {
    setLoading(true);
    setError(null);
    try {
      const result = await getQuote();
      setData(result.data);
    } catch (err) {
      setError(err.message);
    }
    setLoading(false);
  };

  const switchTab = (tab) => {
    setActiveTab(tab);
    setData(null);
    setError(null);
  };

  return (
    <div className="card">
      <h2>API Explorer</h2>
      <p style={{ color: '#888', marginBottom: '20px' }}>
        Demonstrates using the <code>requests</code> library to fetch data from public APIs
      </p>

      <div className="tabs">
        <button className={activeTab === 'joke' ? 'active' : ''} onClick={() => switchTab('joke')}>
          Joke
        </button>
        <button className={activeTab === 'github' ? 'active' : ''} onClick={() => switchTab('github')}>
          GitHub
        </button>
        <button className={activeTab === 'country' ? 'active' : ''} onClick={() => switchTab('country')}>
          Country
        </button>
        <button className={activeTab === 'quote' ? 'active' : ''} onClick={() => switchTab('quote')}>
          Quote
        </button>
      </div>

      {/* Joke Tab */}
      {activeTab === 'joke' && (
        <div>
          <button className="btn-primary" onClick={fetchJoke} disabled={loading}>
            {loading ? 'Loading...' : 'Get Random Joke'}
          </button>
          {data && (
            <div className="results">
              <p className="joke-setup">{data.setup}</p>
              <p className="joke-punchline">{data.punchline}</p>
            </div>
          )}
        </div>
      )}

      {/* GitHub Tab */}
      {activeTab === 'github' && (
        <div>
          <div className="form-group">
            <label>GitHub Username</label>
            <input
              type="text"
              value={username}
              onChange={e => setUsername(e.target.value)}
              placeholder="Enter username"
            />
          </div>
          <button className="btn-primary" onClick={fetchGithub} disabled={loading}>
            {loading ? 'Loading...' : 'Fetch User'}
          </button>
          {data && (
            <div className="results">
              {data.avatar_url && <img src={data.avatar_url} alt="Avatar" className="avatar" />}
              <div className="data-card">
                <div className="data-row">
                  <span className="key">Name</span>
                  <span className="value">{data.name || 'N/A'}</span>
                </div>
                <div className="data-row">
                  <span className="key">Username</span>
                  <span className="value">{data.login}</span>
                </div>
                <div className="data-row">
                  <span className="key">Location</span>
                  <span className="value">{data.location || 'N/A'}</span>
                </div>
                <div className="data-row">
                  <span className="key">Public Repos</span>
                  <span className="value">{data.public_repos}</span>
                </div>
                <div className="data-row">
                  <span className="key">Followers</span>
                  <span className="value">{data.followers?.toLocaleString()}</span>
                </div>
                <div className="data-row">
                  <span className="key">Following</span>
                  <span className="value">{data.following}</span>
                </div>
                <div className="data-row">
                  <span className="key">Joined</span>
                  <span className="value">{data.created_at}</span>
                </div>
                {data.bio && (
                  <div className="data-row">
                    <span className="key">Bio</span>
                    <span className="value">{data.bio}</span>
                  </div>
                )}
              </div>
            </div>
          )}
        </div>
      )}

      {/* Country Tab */}
      {activeTab === 'country' && (
        <div>
          <div className="form-group">
            <label>Country Name</label>
            <input
              type="text"
              value={country}
              onChange={e => setCountry(e.target.value)}
              placeholder="Enter country name"
            />
          </div>
          <button className="btn-primary" onClick={fetchCountry} disabled={loading}>
            {loading ? 'Loading...' : 'Fetch Country'}
          </button>
          {data && (
            <div className="results">
              {data.flag && <img src={data.flag} alt="Flag" className="flag" />}
              <div className="data-card">
                <div className="data-row">
                  <span className="key">Name</span>
                  <span className="value">{data.name}</span>
                </div>
                <div className="data-row">
                  <span className="key">Official Name</span>
                  <span className="value">{data.official_name}</span>
                </div>
                <div className="data-row">
                  <span className="key">Capital</span>
                  <span className="value">{data.capital}</span>
                </div>
                <div className="data-row">
                  <span className="key">Population</span>
                  <span className="value">{data.population?.toLocaleString()}</span>
                </div>
                <div className="data-row">
                  <span className="key">Region</span>
                  <span className="value">{data.region}</span>
                </div>
                <div className="data-row">
                  <span className="key">Subregion</span>
                  <span className="value">{data.subregion}</span>
                </div>
                <div className="data-row">
                  <span className="key">Languages</span>
                  <span className="value">{data.languages?.join(', ')}</span>
                </div>
                <div className="data-row">
                  <span className="key">Currencies</span>
                  <span className="value">{data.currencies?.join(', ')}</span>
                </div>
              </div>
            </div>
          )}
        </div>
      )}

      {/* Quote Tab */}
      {activeTab === 'quote' && (
        <div>
          <button className="btn-primary" onClick={fetchQuote} disabled={loading}>
            {loading ? 'Loading...' : 'Get Random Quote'}
          </button>
          {data && (
            <div className="results">
              <p className="quote">"{data.quote}"</p>
              <p className="quote-author">— {data.author}</p>
            </div>
          )}
        </div>
      )}

      {error && <div className="error">{error}</div>}
    </div>
  );
}

export default ApiExplorer;
