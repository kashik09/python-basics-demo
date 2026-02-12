// MathForm.jsx - A simple form to enter two numbers
// This component lets the user type in numbers

function MathForm({ numberA, numberB, setNumberA, setNumberB }) {
  return (
    <div className="form-row">
      {/* First number input */}
      <div className="form-group">
        <label>Number A</label>
        <input
          type="number"
          value={numberA}
          onChange={(e) => setNumberA(e.target.value)}
          placeholder="Enter first number"
        />
      </div>

      {/* Second number input */}
      <div className="form-group">
        <label>Number B</label>
        <input
          type="number"
          value={numberB}
          onChange={(e) => setNumberB(e.target.value)}
          placeholder="Enter second number"
        />
      </div>
    </div>
  );
}

export default MathForm;
