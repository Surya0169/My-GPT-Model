import { useState, useRef, useEffect } from "react";

const SUGGESTIONS = [
  "Once upon a time",
  "One day, Lily went to the",
  "Tom found a little",
];

const fonts = `@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');`;

const styles = `
  * { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    font-family: 'Syne', sans-serif;
    background: #0e0e14;
    color: #f0f0f5;
    min-height: 100vh;
  }

  .app-shell {
    display: flex;
    flex-direction: column;
    height: 100vh;
    overflow: hidden;
    max-width: 820px;
    margin: 0 auto;
    width: 100%;
  }

  /* Topbar */
  .topbar {
    height: 52px;
    border-bottom: 1px solid rgba(255,255,255,0.06);
    background: #13131f;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 0 20px;
    flex-shrink: 0;
    position: relative;
  }

  .model-pill {
    display: flex;
    align-items: center;
    gap: 7px;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 8px;
    padding: 5px 14px;
    font-size: 13px;
    font-weight: 500;
    color: #f0f0f5;
    font-family: 'Syne', sans-serif;
  }

  .status-dot {
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #22c55e;
    flex-shrink: 0;
  }

  .new-chat-btn {
    position: absolute;
    right: 16px;
    width: 30px; height: 30px;
    border-radius: 8px;
    background: transparent;
    border: 1px solid rgba(255,255,255,0.1);
    color: rgba(255,255,255,0.45);
    font-size: 18px;
    cursor: pointer;
    display: flex; align-items: center; justify-content: center;
    transition: background 0.15s, color 0.15s;
    line-height: 1;
  }

  .new-chat-btn:hover {
    background: rgba(255,255,255,0.08);
    color: #f0f0f5;
  }

  /* Chat area */
  .chat-area {
    flex: 1;
    overflow-y: auto;
    padding: 32px 0 12px;
    display: flex;
    flex-direction: column;
    background: #0e0e14;
  }

  .chat-area::-webkit-scrollbar { width: 4px; }
  .chat-area::-webkit-scrollbar-track { background: transparent; }
  .chat-area::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.1); border-radius: 4px; }

  .chat-inner {
    max-width: 720px;
    width: 100%;
    margin: 0 auto;
    padding: 0 20px;
    flex: 1;
    display: flex;
    flex-direction: column;
  }

  /* Welcome */
  .welcome {
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 10px;
    padding: 80px 20px 40px;
    text-align: center;
    flex: 1;
  }

  .welcome-logo {
    width: 56px; height: 56px;
    background: #fff;
    border-radius: 18px;
    display: flex; align-items: center; justify-content: center;
    margin-bottom: 12px;
  }

  .welcome-logo span {
    color: #0e0e14;
    font-size: 26px;
    font-weight: 700;
  }

  .welcome h1 {
    font-size: 24px;
    font-weight: 600;
    color: #f0f0f5;
  }

  .welcome p {
    font-size: 14px;
    color: rgba(255,255,255,0.35);
  }

  .chips {
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
    justify-content: center;
    margin-top: 24px;
  }

  .chip {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 20px;
    padding: 8px 16px;
    font-size: 12px;
    color: rgba(255,255,255,0.5);
    cursor: pointer;
    transition: all 0.15s;
    font-family: 'Syne', sans-serif;
  }

  .chip:hover {
    background: rgba(255,255,255,0.09);
    color: #f0f0f5;
    border-color: rgba(255,255,255,0.14);
  }

  /* Messages */
  .messages {
    display: flex;
    flex-direction: column;
    gap: 24px;
  }

  .msg-row {
    display: flex;
    gap: 10px;
    align-items: flex-start;
  }

  .msg-row.user { flex-direction: row-reverse; }

  .avatar {
    width: 28px; height: 28px;
    border-radius: 8px;
    flex-shrink: 0;
    display: flex; align-items: center; justify-content: center;
    font-size: 11px;
    font-weight: 700;
    font-family: 'Syne', sans-serif;
  }

  .avatar.ai { background: #fff; color: #0e0e14; }
  .avatar.user-av {
    background: rgba(255,255,255,0.1);
    color: rgba(255,255,255,0.7);
    border: 1px solid rgba(255,255,255,0.08);
  }

  .bubble {
    max-width: 80%;
    padding: 10px 14px;
    font-size: 14px;
    line-height: 1.65;
    font-family: 'Syne', sans-serif;
  }

  .bubble.ai {
    background: #1b1b2a;
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 4px 12px 12px 12px;
    color: #e8e8f0;
  }

  .bubble.user {
    background: #fff;
    color: #0e0e14;
    border-radius: 12px 4px 12px 12px;
  }

  .typing-dots {
    display: flex;
    gap: 4px;
    align-items: center;
    padding: 2px 0;
  }

  .typing-dots span {
    width: 5px; height: 5px;
    border-radius: 50%;
    background: rgba(255,255,255,0.4);
    display: inline-block;
    animation: blink 1.2s ease-in-out infinite;
  }

  .typing-dots span:nth-child(2) { animation-delay: 0.2s; }
  .typing-dots span:nth-child(3) { animation-delay: 0.4s; }

  @keyframes blink {
    0%, 60%, 100% { opacity: 0.25; transform: scale(1); }
    30% { opacity: 1; transform: scale(1.3); }
  }

  /* Input wrap */
  .input-wrap {
    background: #0e0e14;
    padding: 12px 20px 20px;
    flex-shrink: 0;
  }

  .input-box {
    max-width: 720px;
    margin: 0 auto;
    background: #1b1b2a;
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 16px;
    padding: 10px 12px 10px 16px;
    display: flex;
    align-items: flex-end;
    gap: 8px;
    transition: border-color 0.2s;
  }

  .input-box:focus-within {
    border-color: rgba(255,255,255,0.2);
  }

  .input-box textarea {
    flex: 1;
    background: transparent;
    border: none;
    outline: none;
    font-family: 'Syne', sans-serif;
    font-size: 14px;
    color: #f0f0f5;
    resize: none;
    line-height: 1.5;
    max-height: 120px;
    padding: 2px 0;
  }

  .input-box textarea::placeholder { color: rgba(255,255,255,0.22); }

  .send-btn {
    width: 34px; height: 34px;
    border-radius: 10px;
    background: #fff;
    border: none;
    display: flex; align-items: center; justify-content: center;
    cursor: pointer;
    flex-shrink: 0;
    color: #0e0e14;
    font-size: 16px;
    transition: opacity 0.15s, transform 0.1s;
  }

  .send-btn:hover { opacity: 0.85; }
  .send-btn:active { transform: scale(0.93); }
  .send-btn:disabled { opacity: 0.2; cursor: not-allowed; }

  .input-hint {
    max-width: 720px;
    margin: 6px auto 0;
    text-align: center;
    font-size: 11px;
    color: rgba(255,255,255,0.18);
    font-family: 'Syne', sans-serif;
  }

  /* Gold and black theme */
  #root { width: 100%; border: none; background: #000; }
  body, .chat-area, .input-wrap { background: #0a0a0a; color: #f5ecd0; }
  .topbar { background: #000; border-bottom: 1px solid #5c4a14; }
  .model-pill, .new-chat-btn, .chip { background: #141414; border-color: #8a701f; color: #d4af37; }
  .new-chat-btn:hover, .chip:hover { background: #d4af37; color: #000; }
  .status-dot { background: #d4af37; }
  .welcome-logo, .avatar.ai, .send-btn { background: #d4af37; color: #000; }
  .welcome h1 { color: #d4af37; }
  .bubble { text-align: left; }
  .bubble.ai { background: #141414; border-color: #5c4a14; color: #f5ecd0; }
  .bubble.user { background: #d4af37; color: #000; }
  .avatar.user-av { background: #141414; color: #d4af37; border-color: #d4af37; }
  .typing-dots span { background: #d4af37; }
  .input-box { background: #141414; border-color: #8a701f; }
  .input-box:focus-within { border-color: #d4af37; }
  .input-hint { color: #8a701f; }
`;

export default function App() {
  const [messages, setMessages] = useState([]);
  const [prompt, setPrompt] = useState("");
  const [loading, setLoading] = useState(false);
  const textareaRef = useRef(null);
  const chatBottomRef = useRef(null);

  useEffect(() => {
    chatBottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages, loading]);

  const autoResize = () => {
    const ta = textareaRef.current;
    if (!ta) return;
    ta.style.height = "auto";
    ta.style.height = Math.min(ta.scrollHeight, 120) + "px";
  };

  const handleKey = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      if (prompt.trim() && !loading) send();
    }
  };

  const send = async () => {
    if (!prompt.trim() || loading) return;
    const userText = prompt.trim();
    setMessages((prev) => [...prev, { role: "user", text: userText }]);
    setPrompt("");
    if (textareaRef.current) textareaRef.current.style.height = "auto";
    setLoading(true);

    try {
      const res = await fetch("http://127.0.0.1:8000/generate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: userText }),
      });
      const data = await res.json();
      setMessages((prev) => [...prev, { role: "ai", text: (data.response || "").split("<|endoftext|>").find((t) => t.trim()) || "No response received." }]);
    } catch {
      setMessages((prev) => [
        ...prev,
        { role: "ai", text: "Error connecting to backend. Make sure your server is running on port 8000." },
      ]);
    }
    setLoading(false);
  };

  return (
    <>
      <style>{fonts}</style>
      <style>{styles}</style>

      <div className="app-shell">
        {/* Topbar */}
        <div className="topbar">
          <div className="model-pill">
            <span className="status-dot" />
            My GPT Model
          </div>
          <button
            className="new-chat-btn"
            title="New chat"
            onClick={() => setMessages([])}
          >
            +
          </button>
        </div>

        {/* Chat */}
        <div className="chat-area">
          <div className="chat-inner">
            {messages.length === 0 ? (
              <div className="welcome">
                <div className="welcome-logo"><span>G</span></div>
                <h1>My GPT Model</h1>
                <p>Send a prompt to get started</p>
                <div className="chips">
                  {SUGGESTIONS.map((s) => (
                    <div key={s} className="chip" onClick={() => setPrompt(s)}>
                      {s}
                    </div>
                  ))}
                </div>
              </div>
            ) : (
              <div className="messages">
                {messages.map((m, i) => (
                  <div key={i} className={`msg-row ${m.role}`}>
                    <div className={`avatar ${m.role === "user" ? "user-av" : "ai"}`}>
                      {m.role === "user" ? "U" : "G"}
                    </div>
                    <div className={`bubble ${m.role}`}>{m.text}</div>
                  </div>
                ))}
                {loading && (
                  <div className="msg-row">
                    <div className="avatar ai">G</div>
                    <div className="bubble ai">
                      <div className="typing-dots">
                        <span /><span /><span />
                      </div>
                    </div>
                  </div>
                )}
                <div ref={chatBottomRef} />
              </div>
            )}
          </div>
        </div>

        {/* Input */}
        <div className="input-wrap">
          <div className="input-box">
            <textarea
              ref={textareaRef}
              rows={1}
              placeholder="Enter a prompt…"
              value={prompt}
              onChange={(e) => { setPrompt(e.target.value); autoResize(); }}
              onKeyDown={handleKey}
            />
            <button
              className="send-btn"
              onClick={send}
              disabled={!prompt.trim() || loading}
            >
              ↑
            </button>
          </div>
          <p className="input-hint">Enter to send · Shift+Enter for new line</p>
        </div>
      </div>
    </>
  );
}
