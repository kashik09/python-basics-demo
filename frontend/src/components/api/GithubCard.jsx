// GithubCard.jsx - Shows GitHub user info
// Lets you search for any GitHub user

import { useState } from 'react';
import Button from '../common/Button';
import ErrorMessage from '../common/ErrorMessage';

function GithubCard() {
  // State variables
  const [username, setUsername] = useState('torvalds');
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Function to fetch GitHub user
  async function getUser() {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`http://localhost:8000/api/github/${username}`);
      const data = await response.json();

      if (response.ok) {
        setUser(data.data);
      } else {
        setError('User not found');
      }
    } catch (err) {
      setError('Could not connect to server');
    }

    setLoading(false);
  }

  return (
    <div>
      {/* Username input */}
      <div className="form-group">
        <label>GitHub Username</label>
        <input
          type="text"
          value={username}
          onChange={(e) => setUsername(e.target.value)}
          placeholder="Enter username"
        />
      </div>

      <Button onClick={getUser} disabled={loading}>
        {loading ? 'Loading...' : 'Search User'}
      </Button>

      <ErrorMessage message={error} />

      {/* Show user info */}
      {user && (
        <div className="results">
          {user.avatar_url && (
            <img src={user.avatar_url} alt="Avatar" className="avatar" />
          )}
          <div className="data-card">
            <div className="data-row">
              <span className="key">Name</span>
              <span className="value">{user.name || 'Not set'}</span>
            </div>
            <div className="data-row">
              <span className="key">Username</span>
              <span className="value">{user.login}</span>
            </div>
            <div className="data-row">
              <span className="key">Location</span>
              <span className="value">{user.location || 'Not set'}</span>
            </div>
            <div className="data-row">
              <span className="key">Public Repos</span>
              <span className="value">{user.public_repos}</span>
            </div>
            <div className="data-row">
              <span className="key">Followers</span>
              <span className="value">{user.followers}</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default GithubCard;
