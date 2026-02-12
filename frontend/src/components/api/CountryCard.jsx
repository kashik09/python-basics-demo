// CountryCard.jsx - Shows country information
// Search for any country and see its details

import { useState } from 'react';
import Button from '../common/Button';
import ErrorMessage from '../common/ErrorMessage';

function CountryCard() {
  // State variables
  const [countryName, setCountryName] = useState('kenya');
  const [country, setCountry] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  // Function to fetch country info
  async function getCountry() {
    setLoading(true);
    setError(null);

    try {
      const response = await fetch(`http://localhost:8000/api/country/${countryName}`);
      const data = await response.json();

      if (response.ok) {
        setCountry(data.data);
      } else {
        setError('Country not found');
      }
    } catch (err) {
      setError('Could not connect to server');
    }

    setLoading(false);
  }

  return (
    <div>
      {/* Country input */}
      <div className="form-group">
        <label>Country Name</label>
        <input
          type="text"
          value={countryName}
          onChange={(e) => setCountryName(e.target.value)}
          placeholder="Enter country name"
        />
      </div>

      <Button onClick={getCountry} disabled={loading}>
        {loading ? 'Loading...' : 'Search Country'}
      </Button>

      <ErrorMessage message={error} />

      {/* Show country info */}
      {country && (
        <div className="results">
          {country.flag && (
            <img src={country.flag} alt="Flag" className="flag" />
          )}
          <div className="data-card">
            <div className="data-row">
              <span className="key">Name</span>
              <span className="value">{country.name}</span>
            </div>
            <div className="data-row">
              <span className="key">Capital</span>
              <span className="value">{country.capital}</span>
            </div>
            <div className="data-row">
              <span className="key">Population</span>
              <span className="value">{country.population?.toLocaleString()}</span>
            </div>
            <div className="data-row">
              <span className="key">Region</span>
              <span className="value">{country.region}</span>
            </div>
            <div className="data-row">
              <span className="key">Languages</span>
              <span className="value">{country.languages?.join(', ')}</span>
            </div>
          </div>
        </div>
      )}
    </div>
  );
}

export default CountryCard;
