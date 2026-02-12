// ResultsDisplay.jsx - Shows all the math results in a grid
// Uses the ResultCard component for each result

import ResultCard from './ResultCard';

function ResultsDisplay({ results, showAdvanced }) {
  // If no results yet, don't show anything
  if (!results) {
    return null;
  }

  return (
    <div className="results">
      <h3>Results</h3>
      <div className="result-grid">
        {/* Basic operations */}
        <ResultCard label="Sum" value={results.sum} />
        <ResultCard label="Difference" value={results.difference} />
        <ResultCard label="Product" value={results.product} />
        <ResultCard label="Division" value={results.division} />
        <ResultCard label="Power" value={results.power} />

        {/* Advanced operations (only if checkbox is checked) */}
        {showAdvanced && (
          <>
            <ResultCard label="Modulo" value={results.modulo} />
            <ResultCard label="Floor Div" value={results.floor_div} />
          </>
        )}
      </div>
    </div>
  );
}

export default ResultsDisplay;
