// ErrorMessage.jsx - Shows error messages in red
// Simple component to display errors

function ErrorMessage({ message }) {
  // Don't show anything if there's no error
  if (!message) {
    return null;
  }

  return (
    <div className="error">
      {message}
    </div>
  );
}

export default ErrorMessage;
