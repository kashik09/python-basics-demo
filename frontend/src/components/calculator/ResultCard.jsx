// ResultCard.jsx - Shows one result (like "Sum: 15")
// This is a small reusable component

function ResultCard({ label, value }) {
  return (
    <div className="result-item">
      <div className="label">{label}</div>
      <div className="value">{value}</div>
    </div>
  );
}

export default ResultCard;
