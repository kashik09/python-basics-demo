// JokeCard.jsx - Shows a random joke
// Simple component that fetches and displays jokes

import { useState } from 'react';
import Button from '../common/Button';
import ErrorMessage from '../common/ErrorMessage';

function JokeCard() {
  // State for storing the joke
  const [joke, setJoke] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Function to fetch a joke
  async function getJoke() {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch('http://localhost:8000/api/joke');
      const data = await response.json();

      if (response.ok) {
        setJoke(data.data);
      } else {
        setError('Could not get joke');
      }
    } catch (err) {
      setError('Could not connect to server');
    }

    setLoading(false);
  }

  return (
    <div>
      <Button onClick={getJoke} disabled={loading}>
        {loading ? 'Loading...' : 'Get Random Joke'}
      </Button>

      <ErrorMessage message={error} />

      {joke && (
        <div className="results">
          <p className="joke-setup">{joke.setup}</p>
          <p className="joke-punchline">{joke.punchline}</p>
        </div>
      )}
    </div>
  );
}

export default JokeCard;
