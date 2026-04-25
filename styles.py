# styles.py
# ============================================================
# CSS styles injected into the Streamlit app
# ============================================================

CALCULATOR_CSS = """
<style>
/* ── Global Reset & Font ─────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Page Background ─────────────────────────────────────── */
.stApp {
    background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 50%, #ffffff 100%);
    min-height: 100vh;
}

/* ── Main Title ──────────────────────────────────────────── */
.calc-title {
    text-align: center;
    font-size: 2.2rem;
    font-weight: 700;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.2rem;
    letter-spacing: -0.5px;
}

.calc-subtitle {
    text-align: center;
    color: #475569;
    font-size: 0.95rem;
    margin-bottom: 1.5rem;
    letter-spacing: 0.5px;
}

/* ── Display Screen ──────────────────────────────────────── */
.display-container {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 18px;
    padding: 24px;
    margin-bottom: 18px;
    box-shadow: 0 14px 34px rgba(15,23,42,0.08);
}

.display-expression {
    font-family: 'JetBrains Mono', monospace;
    color: #475569;
    font-size: 0.95rem;
    min-height: 24px;
    text-align: right;
    overflow-x: auto;
    white-space: nowrap;
    margin-bottom: 8px;
}

.display-result {
    font-family: 'JetBrains Mono', monospace;
    color: #0f172a;
    font-size: 2.6rem;
    font-weight: 700;
    text-align: right;
    overflow-x: auto;
    white-space: nowrap;
    min-height: 64px;
    letter-spacing: -1px;
}

.display-result.error {
    color: #b91c1c;
    font-size: 1.3rem;
}

/* ── Calculator Buttons ──────────────────────────────────── */
div.stButton > button {
    width: 100%;
    height: 54px;
    border-radius: 14px;
    border: none;
    font-size: 1rem;
    font-weight: 600;
    font-family: 'Inter', sans-serif;
    cursor: pointer;
    transition: all 0.18s ease;
    box-shadow: 0 6px 18px rgba(15,23,42,0.12);
    position: relative;
    overflow: hidden;
}

div.stButton > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 10px 26px rgba(15,23,42,0.14);
}

div.stButton > button:active {
    transform: translateY(0px) scale(0.97);
}

/* Number buttons */
.num-btn div.stButton > button {
    background: linear-gradient(145deg, #ffffff, #e2e8f0);
    color: #0f172a;
    border: 1px solid #cbd5e1;
}

.num-btn div.stButton > button:hover {
    background: linear-gradient(145deg, #f1f5f9, #e2e8f0);
    border-color: #2563eb;
}

/* Operator buttons */
.op-btn div.stButton > button {
    background: linear-gradient(145deg, #eef2ff, #dbeafe);
    color: #1d4ed8;
    border: 1px solid #93c5fd;
}

.op-btn div.stButton > button:hover {
    background: linear-gradient(145deg, #bfdbfe, #93c5fd);
    color: #0f172a;
}

/* Scientific buttons */
.sci-btn div.stButton > button {
    background: linear-gradient(145deg, #f8fafc, #dbeafe);
    color: #1d4ed8;
    border: 1px solid #93c5fd;
    font-size: 0.9rem;
    font-weight: 600;
}

.sci-btn div.stButton > button:hover {
    background: linear-gradient(145deg, #c7d2fe, #93c5fd);
    color: #0f172a;
}

/* Equals button */
.eq-btn div.stButton > button {
    background: linear-gradient(145deg, #14b8a6, #0f766e);
    color: white;
    border: 1px solid #14b8a6;
    font-size: 1.2rem;
}

.eq-btn div.stButton > button:hover {
    background: linear-gradient(145deg, #2dd4bf, #14b8a6);
    box-shadow: 0 6px 20px rgba(20,184,166,0.25);
}

/* Clear button */
.clear-btn div.stButton > button {
    background: linear-gradient(145deg, #fef2f2, #fee2e2);
    color: #991b1b;
    border: 1px solid #fecaca;
}

.clear-btn div.stButton > button:hover {
    background: linear-gradient(145deg, #fecaca, #fda4af);
    color: #7f1d1d;
}

/* Special action buttons (CE, ±, %) */
.action-btn div.stButton > button {
    background: linear-gradient(145deg, #f8fafc, #e2e8f0);
    color: #334155;
    border: 1px solid #cbd5e1;
    font-size: 0.95rem;
}

.action-btn div.stButton > button:hover {
    background: linear-gradient(145deg, #e2e8f0, #cbd5e1);
    color: #0f172a;
}

/* ── Mode Toggle ─────────────────────────────────────────── */
.stRadio > div {
    background: #ffffff;
    border-radius: 16px;
    padding: 8px;
    border: 1px solid #cbd5e1;
}

/* ── History Panel ───────────────────────────────────────── */
.history-container {
    background: #ffffff;
    border: 1px solid #cbd5e1;
    border-radius: 18px;
    padding: 18px;
    max-height: 520px;
    overflow-y: auto;
}

.history-entry {
    background: #f8fafc;
    border: 1px solid #e2e8f0;
    border-radius: 14px;
    padding: 14px 18px;
    margin-bottom: 10px;
    transition: border-color 0.2s;
}

.history-entry:hover {
    border-color: #93c5fd;
}

.history-expr {
    color: #475569;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.88rem;
    margin-bottom: 5px;
}

.history-result {
    color: #1d4ed8;
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.12rem;
    font-weight: 700;
}

/* ── Divider ─────────────────────────────────────────────── */
.section-divider {
    border: none;
    border-top: 1px solid #cbd5e1;
    margin: 14px 0;
}

/* ── Scrollbar ───────────────────────────────────────────── */
::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: #f8fafc; border-radius: 4px; }
::-webkit-scrollbar-thumb { background: #94a3b8; border-radius: 4px; }

/* ── Responsive ──────────────────────────────────────────── */
@media (max-width: 768px) {
    .display-result { font-size: 1.8rem; }
    .calc-title     { font-size: 1.6rem; }
    div.stButton > button { height: 46px; font-size: 0.9rem; }
}
</style>
"""