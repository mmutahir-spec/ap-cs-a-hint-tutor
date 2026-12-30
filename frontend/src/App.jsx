import { useEffect, useState } from 'react';

const sample = `public class Main {
    public static void main(String[] args) {
        int[] scores = {80, 90, 75};
        for (int i = 0; i <= scores.length; i++) {
            System.out.println(scores[i]);
        }
    }
}`;

export default function App() {
  const [code, setCode] = useState(sample);
  const [question, setQuestion] = useState('Why does my loop cause an error?');
  const [level, setLevel] = useState(1);
  const [hint, setHint] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const [sessions, setSessions] = useState([]);

  async function loadSessions() {
    try {
      const r = await fetch('/api/sessions');
      if (r.ok) setSessions((await r.json()).sessions || []);
    } catch {}
  }
  useEffect(() => { loadSessions(); }, []);

  async function getHint() {
    setError(''); setHint('');
    if (!code.trim() || !question.trim()) { setError('Enter both your code and your question.'); return; }
    setLoading(true);
    try {
      const r = await fetch('/api/hint', {
        method: 'POST', headers: {'Content-Type':'application/json'},
        body: JSON.stringify({code, question, level})
      });
      const data = await r.json();
      if (!r.ok) throw new Error(data.detail || 'Request failed.');
      setHint(data.hint); await loadSessions();
    } catch (e) {
      setError(e.message + ' Make sure the backend is running on port 8000.');
    } finally { setLoading(false); }
  }

  return <main className="shell">
    <header><a className="brand" href="#"><b>{'</>'}</b> Hint Tutor</a><span>AP COMPUTER SCIENCE A · DEMO MODE</span></header>
    <section className="hero"><div className="eyebrow">LEARN BY DEBUGGING</div><h1>Get a hint.<br/><em>Keep doing the thinking.</em></h1><p>Paste your Java code, explain what you're stuck on, and work toward the solution one hint at a time.</p></section>
    <section className="layout">
      <div className="panel editor">
        <div className="panelhead"><h2><small>01</small> Your Java code</h2><span className="tag">JAVA</span></div>
        <textarea className="code" aria-label="Java code" spellCheck="false" value={code} onChange={e=>setCode(e.target.value)}/>
        <label htmlFor="question">What are you stuck on?</label>
        <textarea id="question" className="question" value={question} onChange={e=>setQuestion(e.target.value)} placeholder="Describe the error or question..."/>
        <div className="controls"><div><label htmlFor="level">Hint level</label><select id="level" value={level} onChange={e=>setLevel(Number(e.target.value))}><option value="1">1 · Small nudge</option><option value="2">2 · More direction</option><option value="3">3 · Stronger guidance</option></select></div><button onClick={getHint} disabled={loading}>{loading?'Thinking...':'Get a hint →'}</button></div>
        {error && <div className="error" role="alert">{error}</div>}
      </div>
      <aside><div className="panel hint"><div className="panelhead"><h2><small>02</small> Your hint</h2><span className="spark">✳</span></div>
        {hint ? <div className="result"><span>HINT {level}</span><p>{hint}</p></div> : <div className="empty"><div>✧</div><h3>Your next step starts here.</h3><p>Your hint appears here. Start with a small nudge before asking for more help.</p></div>}
      </div><div className="tip"><b>Try this:</b> Before changing your code, predict what each variable contains. Then compare your prediction with the program.</div></aside>
    </section>
    <section className="panel history"><div className="panelhead"><h2><small>03</small> Recent practice</h2><span>{sessions.length} saved</span></div>
      {sessions.length===0?<p className="muted">Your hint sessions will appear here after you practice.</p>:sessions.map(s=><article key={s.id}><b>{s.question}</b><p>{s.hint}</p><small>Level {s.level}</small></article>)}
    </section>
    <footer>Built for practice, not answer-copying. <span>Rule-based demo · No AI API costs</span></footer>
  </main>;
}
