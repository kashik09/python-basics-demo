// QuoteCard.jsx - Shows random inspirational quotes
// Simple component to get motivation!

import { useState } from 'react';
import Button from '../common/Button';
import ErrorMessage from '../common/ErrorMessage';

function QuoteCard() {
  // State for storing the quote
  const [quote, setQuote] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Function to fetch a quote
  async function getQuote() {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch('http://localhost:8000/api/quote');
      const data = await response.json();

      if (response.ok) {
        setQuote(data.data);
      } else {
        setError('Could not get quote');
      }
    } catch (err) {
      setError('Could not connect to server');
    }

    setLoading(false);
  }

  return (
    <div>
      <Button onClick={getQuote} disabled={loading}>
        {loading ? 'Loading...' : 'Get Random Quote'}
      </Button>

      <ErrorMessage message={error} />

      {quote && (
        <div className="results">
          <p className="quote">"{quote.quote}"</p>
          <p className="quote-author">— {quote.author}</p>
        </div>
      )}
    </div>
  );
}

export default QuoteCard;
