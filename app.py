import streamlit as st
from chatbot import get_answer, knowledge_base

st.set_page_config(
    page_title="Python Q&A Chatbot",
    page_icon="💬",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown(
    """
    <style>
    :root {
        --ink: #172033;
        --muted: #68738a;
        --accent: #6558d3;
        --accent-dark: #5145bd;
        --line: #e7eaf2;
        --surface: #ffffff;
    }
    .stApp {
        background:
            radial-gradient(ellipse at 12% 0%, rgba(117, 104, 226, .11), transparent 34rem),
            #f7f8fc;
        color: var(--ink);
    }
    .block-container { max-width: 900px; padding: 3rem 1.25rem 7rem; }
    [data-testid="stSidebar"] { background: #fff; border-right: 1px solid var(--line); }
    [data-testid="stSidebar"], [data-testid="stSidebar"] * { color: #111827 !important; }
    [data-testid="stSidebar"] hr { border-color: #cbd5e1; }
    .eyebrow {
        color: var(--accent); font-size: .73rem; font-weight: 750;
        letter-spacing: .12em; text-transform: uppercase; margin-bottom: .25rem;
    }
    .hero-title {
        color: var(--ink); font-size: clamp(2rem, 5vw, 2.75rem); font-weight: 780;
        line-height: 1.08; letter-spacing: -.045em; margin: .25rem 0 .65rem;
    }
    .hero-copy { color: var(--muted); font-size: 1.04rem; line-height: 1.65; max-width: 44rem; margin: 0; }
    .status-pill {
        display: inline-flex; align-items: center; gap: .45rem; border: 1px solid #dcd9fa;
        border-radius: 999px; background: #f0efff; color: #5145bd; font-size: .78rem;
        font-weight: 650; padding: .42rem .72rem; margin-top: 1.1rem;
    }
    .status-dot { width: .45rem; height: .45rem; border-radius: 50%; background: #6c5ce7; }
    .welcome-card {
        margin: 1.6rem 0 1rem; padding: 1.35rem 1.5rem; border: 1px solid var(--line);
        border-radius: 20px; background: rgba(255, 255, 255, .88);
        box-shadow: 0 10px 28px rgba(35, 43, 70, .045);
    }
    .welcome-title { font-size: 1.14rem; font-weight: 720; color: var(--ink); margin-bottom: .35rem; }
    .welcome-copy { color: var(--muted); line-height: 1.55; margin: 0; }
    [data-testid="stChatMessage"] {
        border: 1px solid var(--line); border-radius: 18px; background: var(--surface);
        padding: .4rem .85rem; margin: .65rem 0; box-shadow: 0 5px 18px rgba(35, 43, 70, .035);
    }
    [data-testid="stChatInput"] {
        border-color: #dfe2ed; border-radius: 16px; box-shadow: 0 8px 24px rgba(35, 43, 70, .08);
    }
    .stButton > button {
        border-radius: 12px; min-height: 2.65rem; border-color: #e0e2ec;
        background: white; color: #303950; font-weight: 600; transition: all .15s ease;
    }
    .stButton > button:hover { border-color: #b9b3f0; color: var(--accent-dark); background: #f8f7ff; }
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 { letter-spacing: -.02em; }
    @media (max-width: 640px) {
        .block-container { padding: 1.4rem .8rem 6rem; }
        .hero-copy { font-size: .96rem; }
        .welcome-card { padding: 1.05rem; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("## Python Guide")
    st.caption("A small question-answering assistant for Python learners.")
    st.divider()
    st.markdown("### How answers are found")
    st.write(
        "Your question is compared with saved Python questions using TF-IDF "
        "and cosine similarity. The closest matching answer is shown."
    )
    st.markdown("### Topics in this knowledge base")
    st.write(
        "Python basics · data types · functions · control flow · "
        "object-oriented programming · errors · files · modules"
    )
    st.divider()
    st.caption(
        f"{len(knowledge_base)} saved Q&A entries. Answers come from this "
        "knowledge base; the assistant does not generate or run code."
    )

st.markdown(
    """
    <div class="eyebrow">PERSONAL LEARNING ASSISTANT</div>
    <div class="hero-title">Python Q&amp;A Chatbot</div>
    <p class="hero-copy">
        Ask a question in your own words. I’ll search the Python knowledge base
        and show the closest answer.
    </p>
    <div class="status-pill"><span class="status-dot"></span> Ready to help</div>
    """,
    unsafe_allow_html=True,
)

if "messages" not in st.session_state:
    st.session_state.messages = []
if "suggested_question" not in st.session_state:
    st.session_state.suggested_question = None

if st.session_state.messages:
    left, right = st.columns([5, 1])
    with left:
        st.caption(f"{len(st.session_state.messages) // 2} questions in this chat")
    with right:
        if st.button("End chat", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    for message in st.session_state.messages:
        avatar = "👤" if message["role"] == "user" else "🤖"
        with st.chat_message(message["role"], avatar=avatar):
            st.markdown(message["content"])
else:
    st.markdown(
        """
        <div class="welcome-card">
            <div class="welcome-title">Welcome! What are you learning today?</div>
            <p class="welcome-copy">
                Start with a question below, or choose a prompt to try the chatbot.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    suggestions = [
        "What is Python?",
        "What is the difference between a list and a tuple?",
        "How do I handle exceptions?",
    ]
    columns = st.columns(len(suggestions))
    for column, suggestion in zip(columns, suggestions):
        with column:
            if st.button(suggestion, key=f"suggest_{suggestion}", use_container_width=True):
                st.session_state.suggested_question = suggestion
                st.rerun()

user_question = st.chat_input("Ask about Python: functions, lists, errors…")
if user_question is None:
    user_question = st.session_state.suggested_question
    st.session_state.suggested_question = None

if user_question:
    st.session_state.messages.append({"role": "user", "content": user_question})
    answer = get_answer(user_question)
    st.session_state.messages.append({"role": "assistant", "content": answer})
    st.rerun()