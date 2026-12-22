import {
  useState,
  type SyntheticEvent} from "react";

import {
  Activity,
  BookOpen,
  Database,
  Mic,
  Send,
  Wifi,
} from "lucide-react";

import { sendMessage } from "./services/api";

import type { ChatResponse } from "./types/chat";

import "./App.css";


function App() {

  const [message, setMessage] = useState("");

  const [loading, setLoading] = useState(false);

  const [response, setResponse] =
    useState<ChatResponse | null>(null);

  const [error, setError] = useState("");


  async function handleSubmit(
    event: SyntheticEvent<HTMLFormElement>
  ) {

    event.preventDefault();

    if (!message.trim() || loading) return;

    setLoading(true);

    setError("");

    setResponse(null);

    try {

      const result = await sendMessage({
        message,
        session_id: "demo-session",
      });

      setResponse(result);

    } catch {

      setError(
        "Unable to connect to CHAI Voice. Please check your connection."
      );

    } finally {

      setLoading(false);

    }
  }


  return (

    <main className="app-container">

      <header className="topbar">

        <div className="brand">

          <div className="brand-icon">
            <Activity size={23} />
          </div>


          <div className="brand-text">
          </div>
          <div>
            <h1 className="brand-title">CHAI AI Voice</h1>
            <span>Health Worker Assistant</span>
          </div>

        </div>

        <div className="connection-status">
          <Wifi size={15} />
          <span>Development mode</span>
        </div>

      </header>


      <section className="hero">

        <span className="eyebrow">
          FRONTLINE HEALTH SUPPORT
        </span>

        <h2>
          How can I help you today?
        </h2>

        <p>
          Ask about approved health guidance or
          healthcare facility operations.
        </p>

      </section>


      <section className="capability-grid">

        <div className="capability-card">

          <BookOpen size={23} />

          <h3>Clinical guidance</h3>

          <p>
            Access trusted health information.
          </p>

        </div>


        <div className="capability-card">

          <Database size={23} />

          <h3>Operations</h3>

          <p>
            Understand facility resources.
          </p>

        </div>

      </section>


      <section className="chat-section">

        <form onSubmit={handleSubmit}>

          <label htmlFor="question">
            Ask CHAI AI Voice Assistant
          </label>

          <textarea
            id="question"
            value={message}
            onChange={(event) =>
              setMessage(event.target.value)
            }
            placeholder="Type your question here..."
            rows={4}
          />

          <div className="input-actions">

            <button
              type="button"
              className="voice-button"
              disabled
              title="Voice recording will be implemented on Day 8"
            >
              <Mic size={19} />
              Voice coming soon
            </button>

            <button
              type="submit"
              className="send-button"
              disabled={loading || !message.trim()}
            >
              {loading ? "Processing..." : "Ask CHAI"}
              <Send size={17} />
            </button>

          </div>

        </form>


        {error && (

          <div className="error-message">
            {error}
          </div>

        )}


        {response && (

          <div className="response-card">

            <div className="response-header">

              <span>CHAI RESPONSE</span>

              <span className="intent-label">
                {response.intent}
              </span>

            </div>

            <p>{response.response}</p>

            <small>
              Workflow status: {response.status}
            </small>

          </div>

        )}

      </section>


      <footer>
        CHAI Voice · AI-assisted health worker support
        <br />
        Not a replacement for qualified clinical judgement.
      </footer>

    </main>

  );
}

export default App;