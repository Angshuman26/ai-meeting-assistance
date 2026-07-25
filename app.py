"""
MeetingMind AI — Streamlit UI
Run with: streamlit run app.py
"""

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ── Page config (must be first Streamlit call) ────────────────────────────────
st.set_page_config(
    page_title="MeetingMind AI",
    page_icon="🎙️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=Inter:wght@300;400;500&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

#MainMenu, footer, header { visibility: hidden; }

/* ── Base ── */
.stApp { background: #080C18; }

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0D1120;
    border-right: 1px solid #1C2235;
}
[data-testid="stSidebar"] .block-container { padding-top: 2rem; }

/* ── Inputs ── */
.stTextInput > div > div > input {
    background: #141928 !important;
    border: 1px solid #252D45 !important;
    border-radius: 8px !important;
    color: #E0E4F0 !important;
    font-family: 'Inter', sans-serif !important;
}
.stTextInput > div > div > input:focus {
    border-color: #6C63FF !important;
    box-shadow: 0 0 0 3px #6C63FF20 !important;
}
.stSelectbox > div > div {
    background: #141928 !important;
    border: 1px solid #252D45 !important;
    border-radius: 8px !important;
    color: #E0E4F0 !important;
}

/* ── Primary button ── */
.stButton > button {
    background: linear-gradient(135deg, #6C63FF 0%, #4F46E5 100%);
    color: #ffffff;
    border: none;
    border-radius: 9px;
    padding: 0.65rem 1.4rem;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 600;
    font-size: 0.92rem;
    width: 100%;
    letter-spacing: 0.3px;
    transition: all 0.18s ease;
    cursor: pointer;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #7B74FF 0%, #5C53F0 100%);
    transform: translateY(-1px);
    box-shadow: 0 6px 24px #6C63FF35;
}
.stButton > button:active { transform: translateY(0); }
.stButton > button:disabled {
    background: #252D45 !important;
    color: #4A5268 !important;
    cursor: not-allowed;
    transform: none;
    box-shadow: none;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    background: #0D1120;
    border: 1px solid #1C2235;
    border-radius: 10px;
    padding: 5px;
    gap: 3px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #6B7280;
    border-radius: 7px;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 500;
    font-size: 0.87rem;
    padding: 8px 18px;
    border: none;
    transition: all 0.15s;
}
.stTabs [data-baseweb="tab"]:hover { color: #C0C7DB; background: #171D30; }
.stTabs [data-baseweb="tab"][aria-selected="true"] {
    background: #6C63FF !important;
    color: #ffffff !important;
}
.stTabs [data-baseweb="tab-highlight"] { display: none; }
.stTabs [data-baseweb="tab-border"] { display: none; }

/* ── Chat messages ── */
[data-testid="stChatMessage"] {
    background: #0D1120;
    border: 1px solid #1C2235;
    border-radius: 12px;
    margin-bottom: 10px;
}
[data-testid="stChatInput"] {
    background: #141928;
    border: 1px solid #252D45;
    border-radius: 10px;
}

/* ── Status / spinner ── */
.stStatus {
    background: #0D1120 !important;
    border: 1px solid #1C2235 !important;
    border-radius: 10px !important;
}

/* ── Alerts ── */
.stWarning, .stError {
    border-radius: 10px !important;
    border: none !important;
}

/* ─────────────────────── Custom components ─────────────────────── */

.mm-page-header {
    background: linear-gradient(135deg, #0D1120 0%, #12192E 100%);
    border: 1px solid #1C2235;
    border-radius: 16px;
    padding: 28px 36px;
    margin-bottom: 28px;
    display: flex;
    align-items: center;
    justify-content: space-between;
}
.mm-page-header-left h1 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.9rem;
    font-weight: 700;
    background: linear-gradient(120deg, #6C63FF 0%, #00D4AA 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 0 0 4px 0;
    line-height: 1.2;
}
.mm-page-header-left p {
    color: #6B7280;
    font-size: 0.88rem;
    margin: 0;
}

.mm-badge {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #00D4AA15;
    color: #00D4AA;
    border: 1px solid #00D4AA35;
    border-radius: 20px;
    padding: 6px 14px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.4px;
    font-family: 'Space Grotesk', sans-serif;
}
.mm-badge-violet {
    background: #6C63FF15;
    color: #9B93FF;
    border-color: #6C63FF35;
}

.mm-title-card {
    background: linear-gradient(135deg, #12102B 0%, #0F1A2B 100%);
    border: 1px solid #6C63FF30;
    border-radius: 14px;
    padding: 22px 28px;
    margin-bottom: 22px;
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 16px;
}
.mm-title-card .left h2 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.35rem;
    font-weight: 600;
    color: #E0E4F0;
    margin: 6px 0 0 0;
}
.mm-label {
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.8px;
    color: #6C63FF;
    font-family: 'Space Grotesk', sans-serif;
}
.mm-label-teal { color: #00D4AA; }

.mm-stats-row {
    display: flex;
    gap: 12px;
    margin-top: 10px;
}
.mm-stat {
    background: #0D1120;
    border: 1px solid #1C2235;
    border-radius: 8px;
    padding: 8px 16px;
    text-align: center;
    min-width: 90px;
}
.mm-stat-value {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.15rem;
    font-weight: 700;
    color: #6C63FF;
    display: block;
}
.mm-stat-label {
    font-size: 0.68rem;
    color: #6B7280;
    text-transform: uppercase;
    letter-spacing: 0.8px;
}

.mm-card {
    background: #0D1120;
    border: 1px solid #1C2235;
    border-radius: 12px;
    padding: 24px;
    min-height: 200px;
}
.mm-card-content {
    color: #B8BDD0;
    font-size: 0.9rem;
    line-height: 1.85;
    white-space: pre-wrap;
    margin-top: 12px;
}
.mm-transcript-scroll {
    max-height: 420px;
    overflow-y: auto;
    padding-right: 8px;
}
.mm-transcript-scroll::-webkit-scrollbar { width: 4px; }
.mm-transcript-scroll::-webkit-scrollbar-track { background: transparent; }
.mm-transcript-scroll::-webkit-scrollbar-thumb {
    background: #252D45;
    border-radius: 2px;
}

.mm-chat-divider {
    border-top: 1px solid #1C2235;
    margin: 30px 0 20px;
    padding-top: 20px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.mm-chat-divider h3 {
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.05rem;
    font-weight: 600;
    color: #00D4AA;
    margin: 0;
}

.mm-empty-state {
    text-align: center;
    padding: 100px 20px 80px;
}
.mm-empty-state .icon { font-size: 3.5rem; margin-bottom: 18px; }
.mm-empty-state h3 {
    font-family: 'Space Grotesk', sans-serif;
    color: #C0C7DB;
    font-size: 1.25rem;
    margin: 0 0 10px;
}
.mm-empty-state p {
    color: #6B7280;
    font-size: 0.9rem;
    line-height: 1.7;
    max-width: 380px;
    margin: 0 auto;
}
.mm-empty-state .hint {
    display: inline-block;
    margin-top: 20px;
    background: #6C63FF15;
    border: 1px dashed #6C63FF40;
    border-radius: 10px;
    padding: 12px 20px;
    color: #9B93FF;
    font-size: 0.82rem;
    line-height: 1.6;
}

.mm-sidebar-section {
    font-size: 0.68rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 1.5px;
    color: #4A5268;
    margin: 18px 0 7px;
    font-family: 'Space Grotesk', sans-serif;
}

.mm-howto {
    background: #141928;
    border: 1px solid #1C2235;
    border-radius: 10px;
    padding: 14px 16px;
    margin-top: 8px;
}
.mm-howto-step {
    display: flex;
    align-items: flex-start;
    gap: 10px;
    padding: 7px 0;
    border-bottom: 1px solid #1C2235;
    font-size: 0.8rem;
    color: #8B92A8;
    line-height: 1.4;
}
.mm-howto-step:last-child { border-bottom: none; }
.mm-howto-step .num {
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    color: #6C63FF;
    font-size: 0.75rem;
    min-width: 18px;
    margin-top: 1px;
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)


# ── Session State ─────────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "processed": False,
        "processing": False,
        "result": None,
        "chat_history": [],
        "error": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()


# ── Page Header ───────────────────────────────────────────────────────────────
st.markdown("""
<div class="mm-page-header">
    <div class="mm-page-header-left">
        <h1>🎙️ MeetingMind AI</h1>
        <p>Transform any meeting recording into structured insights — then chat with it</p>
    </div>
    <div>
        <span class="mm-badge">✦ Mistral AI</span>&nbsp;
        <span class="mm-badge mm-badge-violet">✦ RAG Powered</span>
    </div>
</div>
""", unsafe_allow_html=True)


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding: 4px 0 16px;">
        <span style="font-size:2rem;">🎙️</span>
        <h2 style="font-family:'Space Grotesk',sans-serif; color:#E0E4F0;
                   font-size:1.1rem; font-weight:700; margin:6px 0 2px;">MeetingMind</h2>
        <p style="color:#4A5268; font-size:0.75rem; margin:0;">AI Meeting Analyst</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown('<p class="mm-sidebar-section">📂 Source</p>', unsafe_allow_html=True)
    source = st.text_input(
        "source_input",
        placeholder="YouTube URL or /path/to/file.mp4",
        label_visibility="collapsed",
        disabled=st.session_state.processing,
    )

    st.markdown('<p class="mm-sidebar-section">🌐 Language</p>', unsafe_allow_html=True)
    language = st.selectbox(
        "language_select",
        options=["english", "hinglish"],
        format_func=lambda x: "🇬🇧 English" if x == "english" else "🇮🇳 Hinglish",
        label_visibility="collapsed",
        disabled=st.session_state.processing,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    analyze_btn = st.button(
        "🚀  Analyze Meeting",
        disabled=st.session_state.processing or not source,
    )

    if st.session_state.processed:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔄  New Analysis"):
            for k in ["processed", "result", "chat_history", "error"]:
                st.session_state[k] = [] if k == "chat_history" else None if k in ["result","error"] else False
            st.rerun()

    st.divider()

    st.markdown("""
    <div class="mm-howto">
        <div class="mm-howto-step">
            <span class="num">01</span>
            <span>Paste a YouTube URL or a local file path above</span>
        </div>
        <div class="mm-howto-step">
            <span class="num">02</span>
            <span>Choose the spoken language of the meeting</span>
        </div>
        <div class="mm-howto-step">
            <span class="num">03</span>
            <span>Click <b>Analyze Meeting</b> and wait for results</span>
        </div>
        <div class="mm-howto-step">
            <span class="num">04</span>
            <span>Chat with the meeting using the RAG Q&A panel</span>
        </div>
    </div>
    """, unsafe_allow_html=True)


# ── Pipeline Execution ────────────────────────────────────────────────────────
if analyze_btn and source:
    st.session_state.processing = True
    st.session_state.error = None

    try:
        from utils.audio_processor import process_input
        from core.transcriber import transcribe_all
        from core.summarize import summarize, generate_title
        from core.extractor import extract_action_items, extract_key_decisions, extract_questions
        from core.rag_engine import build_rag_chain

        with st.status("⚙️  Running pipeline…", expanded=True) as status:
            st.write("🎵  Extracting audio chunks…")
            chunks = process_input(source)

            st.write("📝  Transcribing audio…")
            transcript = transcribe_all(chunks, language)

            st.write("🏷️  Generating meeting title…")
            title = generate_title(transcript)

            st.write("📋  Summarizing transcript…")
            summary = summarize(transcript)

            st.write("✅  Extracting action items…")
            action_items = extract_action_items(transcript)

            st.write("🔑  Identifying key decisions…")
            decisions = extract_key_decisions(transcript)

            st.write("❓  Finding open questions…")
            questions = extract_questions(transcript)

            st.write("🤖  Building RAG engine…")
            rag_chain = build_rag_chain(transcript)

            status.update(label="✅  Analysis complete!", state="complete", expanded=False)

        st.session_state.result = {
            "title": title,
            "transcript": transcript,
            "summary": summary,
            "action_items": action_items,
            "key_decisions": decisions,
            "open_questions": questions,
            "rag_chain": rag_chain,
        }
        st.session_state.processed = True

    except Exception as e:
        st.session_state.error = str(e)

    finally:
        st.session_state.processing = False
        st.rerun()

elif analyze_btn and not source:
    st.warning("⚠️  Please enter a YouTube URL or file path first.")

# ── Error Banner ──────────────────────────────────────────────────────────────
if st.session_state.error:
    st.error(f"❌  **Error during analysis:**  {st.session_state.error}")


# ── Results ───────────────────────────────────────────────────────────────────
if st.session_state.processed and st.session_state.result:
    r = st.session_state.result

    # Compute quick stats
    word_count  = len(r["transcript"].split())
    action_count = len([l for l in r["action_items"].splitlines() if l.strip() and l.strip()[0].isdigit()])
    decision_count = len([l for l in r["key_decisions"].splitlines() if l.strip() and l.strip()[0].isdigit()])
    question_count = len([l for l in r["open_questions"].splitlines() if l.strip() and l.strip()[0].isdigit()])

    # ── Meeting title + stats ─────────────────────────────────────────────────
    st.markdown(f"""
    <div class="mm-title-card">
        <div class="left">
            <p class="mm-label">📌 Meeting Title</p>
            <h2>{r['title']}</h2>
            <div class="mm-stats-row">
                <div class="mm-stat">
                    <span class="mm-stat-value">{word_count:,}</span>
                    <span class="mm-stat-label">Words</span>
                </div>
                <div class="mm-stat">
                    <span class="mm-stat-value">{action_count}</span>
                    <span class="mm-stat-label">Actions</span>
                </div>
                <div class="mm-stat">
                    <span class="mm-stat-value">{decision_count}</span>
                    <span class="mm-stat-label">Decisions</span>
                </div>
                <div class="mm-stat">
                    <span class="mm-stat-value">{question_count}</span>
                    <span class="mm-stat-label">Questions</span>
                </div>
            </div>
        </div>
        <div>
            <span class="mm-badge">✦ Ready</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Insight tabs ──────────────────────────────────────────────────────────
    tab_summary, tab_actions, tab_decisions, tab_questions, tab_transcript = st.tabs([
        "📋  Summary",
        "✅  Action Items",
        "🔑  Decisions",
        "❓  Questions",
        "📄  Transcript",
    ])

    with tab_summary:
        st.markdown(f"""
        <div class="mm-card">
            <p class="mm-label">Meeting Summary</p>
            <div class="mm-card-content">{r['summary']}</div>
        </div>""", unsafe_allow_html=True)

    with tab_actions:
        st.markdown(f"""
        <div class="mm-card">
            <p class="mm-label">Action Items · {action_count} found</p>
            <div class="mm-card-content">{r['action_items']}</div>
        </div>""", unsafe_allow_html=True)

    with tab_decisions:
        st.markdown(f"""
        <div class="mm-card">
            <p class="mm-label">Key Decisions · {decision_count} found</p>
            <div class="mm-card-content">{r['key_decisions']}</div>
        </div>""", unsafe_allow_html=True)

    with tab_questions:
        st.markdown(f"""
        <div class="mm-card">
            <p class="mm-label">Open Questions · {question_count} found</p>
            <div class="mm-card-content">{r['open_questions']}</div>
        </div>""", unsafe_allow_html=True)

    with tab_transcript:
        st.markdown(f"""
        <div class="mm-card">
            <p class="mm-label">Full Transcript · {word_count:,} words</p>
            <div class="mm-card-content mm-transcript-scroll">{r['transcript']}</div>
        </div>""", unsafe_allow_html=True)

    # ── RAG Chat ──────────────────────────────────────────────────────────────
    from core.rag_engine import ask_question

    st.markdown("""
    <div class="mm-chat-divider">
        <span style="font-size:1.25rem">💬</span>
        <h3>Chat with your meeting</h3>
        <span class="mm-badge mm-badge-violet">RAG · Mistral AI</span>
    </div>
    """, unsafe_allow_html=True)

    # Render history
    for msg in st.session_state.chat_history:
        avatar = "🧑" if msg["role"] == "user" else "🤖"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])

    # New message
    if prompt := st.chat_input("Ask anything about this meeting…"):
        st.session_state.chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="🧑"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("Thinking…"):
                answer = ask_question(r["rag_chain"], prompt)
            st.markdown(answer)

        st.session_state.chat_history.append({"role": "assistant", "content": answer})

    # Clear chat button (only if history exists)
    if st.session_state.chat_history:
        col1, col2, col3 = st.columns([4, 1, 1])
        with col3:
            if st.button("🗑️ Clear chat", use_container_width=True):
                st.session_state.chat_history = []
                st.rerun()

# ── Empty state ───────────────────────────────────────────────────────────────
else:
    st.markdown("""
    <div class="mm-empty-state">
        <div class="icon">🎙️</div>
        <h3>Ready to analyze your meeting</h3>
        <p>Paste a YouTube URL or a local file path in the sidebar,<br>
           choose the language, and click <b>Analyze Meeting</b>.</p>
        <div class="hint">
            Supports MP4, MP3, WAV, and YouTube links<br>
            Works in English and Hinglish
        </div>
    </div>
    """, unsafe_allow_html=True)