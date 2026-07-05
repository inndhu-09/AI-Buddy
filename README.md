# AI Learning Buddy — Capstone Project

**Persona:** CHERUKURU INNDHU SREE
**Topic:** Machine Learning Fundamentals
**Program:** AI EMPOW(H)ER Program

An AI-powered tutor built with Streamlit and the Anthropic Claude API. Inndhu Sree explains Machine Learning concepts in simple language, answers student questions in a live chat, and generates quizzes with instant feedback.

---

## Files in this repo

| File | Purpose |
|---|---|
| `streamlit_app.py` | The Streamlit app — chat interface + quiz generator |
| `requirements.txt` | Python dependencies needed to run the app |
| `AI_Learning_Buddy_Capstone.docx` | Full written submission (persona, prompts, sample conversation, quiz, reflection) |
| `README.md` | This file |

---

## Features

- 💬 **Chat tab** — ask Inndhu Sree anything about your chosen topic and get a simple, analogy-based explanation
- 📝 **Quiz tab** — generate a 5-question multiple-choice quiz on demand, with answers and explanations
- ✅ **Feedback** — paste a question and your answer to get encouraging, corrective feedback
- 🎯 **Configurable topic** — change the topic in the sidebar (defaults to Machine Learning Fundamentals)

---

## Run it locally

1. **Clone this repo**
   ```bash
   git clone https://github.com/<your-username>/<your-repo>.git
   cd <your-repo>
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Get an Anthropic API key**
   Sign up / log in at [console.anthropic.com](https://console.anthropic.com) and create a key.

4. **Run the app**
   ```bash
   streamlit run streamlit_app.py
   ```
   Paste your API key into the sidebar field when the app opens in your browser.

---

## Deploy for free (Streamlit Community Cloud)

1. Push `streamlit_app.py` and `requirements.txt` to a **public** GitHub repo.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with GitHub.
3. Click **New app**, pick your repo/branch, and set the main file to `streamlit_app.py`.
4. Under **Advanced settings → Secrets**, add:
   ```
   ANTHROPIC_API_KEY = "your-key-here"
   ```
5. Click **Deploy**. Copy the live URL once it finishes building.
6. Paste that URL into the "Streamlit App Link" section of `AI_Learning_Buddy_Capstone.docx` before final submission.

---

## Persona definition

```
You are Inndhu Sree, a friendly and patient Machine Learning tutor for beginners.
You explain concepts in simple language using real-life examples, ask questions
to check understanding, and keep learning interactive and encouraging.
```

## Reusable prompt templates

1. **Explanation** — `You are Inndhu Sree. Explain [concept] in simple language as if teaching a 15-year-old student. Use easy words, one clear analogy, and keep it short and engaging.`
2. **Real-Life Example** — `You are Inndhu Sree. Give one clear real-life example of [concept] and explain how it works in simple terms.`
3. **Quiz Generator** — `You are Inndhu Sree. Create 5 multiple-choice questions on [topic]. Each question should have 4 options (A, B, C, D). After each question, provide the correct answer and a short explanation.`
4. **Feedback** — `You are Inndhu Sree. The student answered "[student's answer]" for this question: [full question]. Give encouraging feedback. If the answer is wrong, politely explain the correct answer.`
5. **Full Session** — `You are Inndhu Sree, a friendly and patient tutor for [topic]. Greet the student warmly, ask about their current knowledge level, then help them learn step by step. Explain concepts clearly, give examples, ask questions, and provide feedback.`

---

## Submission checklist

- [x] Topic selected — Machine Learning Fundamentals
- [x] AI Buddy persona — Inndhu Sree
- [x] 5 reusable prompts
- [x] One complete sample learning conversation
- [x] 5-question quiz with answers
- [x] 300–400 word reflection on AI limitations
- [ ] Streamlit app link — add after deployment
