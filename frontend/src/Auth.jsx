
import { useState } from "react";
import "./Auth.css";

function Auth({ onBack, initialMode = "signup", onLogin }) {
  const [isSignup, setIsSignup] = useState(initialMode === "signup");
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirmPassword, setConfirmPassword] = useState("");
  const [message, setMessage] = useState("");

  function handleSubmit(e) {
    e.preventDefault();
    setMessage("");

    const normalizedEmail = email.trim().toLowerCase();

    const users = JSON.parse(
      localStorage.getItem("spec2system_users") || "[]"
    );

    if (isSignup) {
      if (password !== confirmPassword) {
        setMessage("Passwords do not match.");
        return;
      }

      if (users.some(user => user.email === normalizedEmail)) {
        setMessage("This email is already registered. Please sign in.");
        return;
      }

      users.push({
        name: name.trim(),
        email: normalizedEmail,
        password
      });

      localStorage.setItem(
        "spec2system_users",
        JSON.stringify(users)
      );

      setMessage("Account created! You can now sign in.");
      setIsSignup(false);
      setPassword("");
      setConfirmPassword("");
      return;
    }

    const existingUser = users.find(
      user =>
        user.email === normalizedEmail &&
        user.password === password
    );

    if (!existingUser) {
      setMessage("Invalid email or password.");
      return;
    }

    onLogin(existingUser);
  }

  return (
    <div className="auth-page">
      <button className="back-btn" onClick={onBack}>
        ← Back to Home
      </button>

      <div className="auth-card">
        <h1>Spec2System<span>AI</span></h1>

        <h2>{isSignup ? "Create Your Account" : "Welcome Back!"}</h2>

        <p>
          {isSignup
            ? "Start transforming your ideas into blueprints."
            : "Sign in to continue your projects."}
        </p>

        <form onSubmit={handleSubmit}>
          {isSignup && (
            <input
              type="text"
              placeholder="Full Name"
              value={name}
              onChange={e => setName(e.target.value)}
              required
            />
          )}

          <input
            type="email"
            placeholder="Email Address"
            value={email}
            onChange={e => setEmail(e.target.value)}
            required
          />

          <input
            type="password"
            placeholder="Password"
            value={password}
            onChange={e => setPassword(e.target.value)}
            minLength={6}
            required
          />

          {isSignup && (
            <input
              type="password"
              placeholder="Confirm Password"
              value={confirmPassword}
              onChange={e => setConfirmPassword(e.target.value)}
              minLength={6}
              required
            />
          )}

          {message && (
            <p className="auth-message">{message}</p>
          )}

          <button type="submit" className="auth-submit">
            {isSignup ? "Create Account" : "Sign In"}
          </button>
        </form>

        <div className="auth-switch">
          {isSignup
            ? "Already have an account?"
            : "Don't have an account?"}

          <button
            type="button"
            onClick={() => {
              setIsSignup(!isSignup);
              setMessage("");
            }}
          >
            {isSignup ? " Sign In" : " Sign Up"}
          </button>
        </div>
      </div>
    </div>
  );
}

export default Auth;
