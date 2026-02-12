// Button.jsx - A simple reusable button
// Just a basic button that you can customize

function Button({ onClick, disabled, children }) {
  return (
    <button
      className="btn-primary"
      onClick={onClick}
      disabled={disabled}
    >
      {children}
    </button>
  );
}

export default Button;
