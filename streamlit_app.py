"""
AI Learning Buddy — Capstone Streamlit App
Persona: Inndhu Sree | Topic: Machine Learning Fundamentals

Setup:
    pip install streamlit anthropic
    setx ANTHROPIC_API_KEY "your-key-here"   (Windows)
    export ANTHROPIC_API_KEY="your-key-here" (Mac/Linux)

Run locally:
    streamlit run streamlit_app.py

Deploy:
    Push this file (+ requirements.txt) to a public GitHub repo, then deploy
    for free at https://share.streamlit.io (Streamlit Community Cloud).
    Add ANTHROPIC_API_KEY under App settings -> Secrets as:
        ANTHROPIC_API_KEY = "your-key-here"
"""

import streamlit as st
import anthropic

PERSONA_NAME = "CHERUKURU INNDHU SREE"
DEFAULT_TOPIC = "Machine Learning Fundamentals"

PERSONA_SYSTEM_PROMPT = (
    f"You are {PERSONA_NAME}, a friendly and patient Machine Learning tutor for "
    "beginners. You explain concepts in simple language using real-life examples, "
    "ask questions to check understanding, and keep learning interactive and "
    "encouraging."
)

PROMPT_TEMPLATES = {
    "Explanation": (
        f"You are {PERSONA_NAME}. Explain {{concept}} in simple language as if "
        "teaching a 15-year-old student. Use easy words, one clear analogy, and "
        "keep it short and engaging."
    ),
    "Real-Life Example": (
        f"You are {PERSONA_NAME}. Give one clear real-life example of {{concept}} "
        "and explain how it works in simple terms."
    ),
    "Quiz Generator": (
        f"You are {PERSONA_NAME}. Create 5 multiple-choice questions on {{topic}}. "
        "Each question should have 4 options (A, B, C, D). After each question, "
        "provide the correct answer and a short explanation."
    ),
    "Feedback": (
        f"You are {PERSONA_NAME}. The student answered \"{{answer}}\" for this "
        "question: {{question}}. Give encouraging feedback. If the answer is "
        "wrong, politely explain the correct answer."
    ),
}

st.set_page_config(page_title="AI Learning Buddy", page_icon="🎓", layout="centered")

st.title("🎓 AI Learning Buddy")
st.caption(f"Your tutor: **{PERSONA_NAME}**")

# ---------- Sidebar: topic + API key ----------
with st.sidebar:
    st.header("Settings")
    api_key = st.text_input("Anthropic API Key", type="password", help="Get one at console.anthropic.com")
    topic = st.text_input("Topic", value=DEFAULT_TOPIC)
    st.markdown("---")
    st.markdown("**Reusable Prompts** are applied automatically behind the scenes for Chat and Quiz.")

client = anthropic.Anthropic(api_key=api_key) if api_key else None


def ask_claude(user_message: str, system: str = PERSONA_SYSTEM_PROMPT) -> str:
    if not client:
        return "⚠️ Please add your Anthropic API key in the sidebar first."
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=800,
        system=system,
        messages=[{"role": "user", "content": user_message}],
    )
    return "".join(block.text for block in response.content if block.type == "text")


tab_chat, tab_quiz = st.tabs(["💬 Chat with " + PERSONA_NAME, "📝 Quiz"])

# ---------- Chat tab ----------
with tab_chat:
    if "messages" not in st.session_state:
        st.session_state.messages = []

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_input = st.chat_input(f"Ask {PERSONA_NAME} about {topic}...")
    if user_input:
        st.session_state.messages.append({"role": "user", "content": user_input})
        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):
            with st.spinner(f"{PERSONA_NAME} is thinking..."):
                prompt = PROMPT_TEMPLATES["Explanation"].format(concept=user_input)
                reply = ask_claude(prompt)
                st.write(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})

# ---------- Quiz tab ----------
with tab_quiz:
    st.subheader(f"Quiz: {topic}")
    if st.button("Generate 5-question quiz"):
        with st.spinner("Generating quiz..."):
            quiz_prompt = PROMPT_TEMPLATES["Quiz Generator"].format(topic=topic)
            st.session_state.quiz_text = ask_claude(quiz_prompt)

    if "quiz_text" in st.session_state:
        st.markdown(st.session_state.quiz_text)

    st.markdown("---")
    st.subheader("Get feedback on your answer")
    q = st.text_area("Paste the question here")
    a = st.text_input("Your answer")
    if st.button("Check my answer"):
        with st.spinner("Checking..."):
            fb_prompt = PROMPT_TEMPLATES["Feedback"].format(answer=a, question=q)
            st.write(ask_claude(fb_prompt))
