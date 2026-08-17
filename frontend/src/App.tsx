import { useState } from "react";
import "./App.css";

type ActionItem = {
  owner: string;
  task: string;
  deadline: string;
};

type MeetingResult = {
  summary: string;
  decisions: string[];
  action_items: ActionItem[];
};

function App() {
  const [notes, setNotes] = useState("");
  const [result, setResult] = useState<MeetingResult | null>(null);
  const [loading, setLoading] = useState(false);

  async function extractMeetingData() {
    if (!notes.trim()) {
      return;
    }

    try {
      setLoading(true);

      const response = await fetch(
        "http://127.0.0.1:8000/extract_meeting_data",
        {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            notes: notes,
          }),
        }
      );

      if (!response.ok) {
        throw new Error("Failed to extract meeting data");
      }

      const data: MeetingResult = await response.json();

      setResult(data);
    } catch (error) {
      console.error("Error:", error);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="app-container">

      <header className="app-header">
        <h1>Meeting Action Extractor</h1>
        <p>
          Turn raw meeting notes into structured action items and decisions.
        </p>
      </header>

      <section className="input-section">

        <textarea
          value={notes}
          onChange={(event) => setNotes(event.target.value)}
          placeholder="Paste meeting notes here..."
        />

        <button
          onClick={extractMeetingData}
          disabled={loading || !notes.trim()}
        >
          {loading ? "Extracting..." : "Extract Meeting Data"}
        </button>

      </section>

      {result && (
        <section className="results-section">

          <div className="card summary-card">
            <h2>Summary</h2>

            <p className="summary-text">
              {result.summary}
            </p>
          </div>


          <div className="card">
            <h2>Decisions</h2>

            <ul>
              {result.decisions.map((decision, index) => (
                <li
                  key={index}
                  className="decision-item"
                >
                  {decision}
                </li>
              ))}
            </ul>
          </div>


          <div className="card">
            <h2>Action Items</h2>

            <ul>
              {result.action_items.map((item, index) => (
                <li
                  key={index}
                  className="action-item"
                >
                  <span className="action-owner">
                    {item.owner}
                  </span>

                  <span className="action-task">
                    {item.task}
                  </span>

                  <span className="action-deadline">
                    {item.deadline || "No deadline"}
                  </span>
                </li>
              ))}
            </ul>
          </div>

        </section>
      )}

    </main>
  );
}

export default App;