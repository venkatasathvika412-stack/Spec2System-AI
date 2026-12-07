
import { useState } from "react";
import Auth from "./Auth";
import Generator from "./Generator";
import "./App.css";

function App() {
  const [showAuth, setShowAuth] = useState(false);
  const [authMode, setAuthMode] = useState("signup");

  const [currentUser, setCurrentUser] = useState(() => {
    const savedSession = localStorage.getItem("spec2system_session");

    try {
      return savedSession ? JSON.parse(savedSession) : null;
    } catch {
      return null;
    }
  });

  const handleLogin = (user) => {
    const session = {
      name: user.name,
      email: user.email
    };

    localStorage.setItem(
      "spec2system_session",
      JSON.stringify(session)
    );

    setCurrentUser(session);
    setShowAuth(false);
  };

  const handleLogout = () => {
    localStorage.removeItem("spec2system_session");
    setCurrentUser(null);
  };

  if (showAuth) {
    return (
      <Auth
        initialMode={authMode}
        onBack={() => setShowAuth(false)}
        onLogin={handleLogin}
      />
    );
  }

  if (currentUser) {
    return (
      <div>
        <header className="dashboard-header">
          <h2>Spec2System AI</h2>

          <div>
            <span>Welcome, {currentUser.name}</span>

            <button onClick={handleLogout}>
              Logout
            </button>
          </div>
        </header>

        <Generator />
      </div>
    );
  }

  return (
    <div className="landing-page">
      <nav className="navbar">
        <h2>Spec2System AI</h2>

        <div>
          <button
            onClick={() => {
              setAuthMode("signin");
              setShowAuth(true);
            }}
          >
            Sign In
          </button>

          <button
            onClick={() => {
              setAuthMode("signup");
              setShowAuth(true);
            }}
          >
            Get Started
          </button>
        </div>
      </nav>

      <main className="hero">
        <p>AI-POWERED SOFTWARE PLANNING</p>

        <h1>
          Transform Your Ideas Into
          <span> Development Blueprints</span>
        </h1>

        <p>
          Convert natural language software ideas into
          structured, implementation-ready development plans.
        </p>

        <button
          onClick={() => {
            setAuthMode("signup");
            setShowAuth(true);
          }}
        >
          Start Building →
        </button>
      </main>
    </div>
  );
}

export default App;
