# 🎓 AI Study Buddy

> **Learn with clarity. Stay focused. Make progress.**  
> An AI-powered study companion built with Streamlit and Google Gemini.

<p align="left">
  <img src="https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.8+" />
  <img src="https://img.shields.io/badge/Streamlit-App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white" alt="Streamlit" />
  <img src="https://img.shields.io/badge/Google-Gemini-4285F4?style=for-the-badge&logo=google&logoColor=white" alt="Google Gemini" />
</p>

---

## ✨ Overview

AI Study Buddy is a student-focused assistant designed to make studying more interactive and manageable. It combines AI-powered learning support with focus tools and small, practical steps to help overcome procrastination.

## 🚀 Features

### 🤖 AI Study Chat
- **Socratic Tutor:** Learn through guided questions.
- **ELI5 Mode:** Break down complex concepts using simple explanations and analogies.
- **Exam Prep Coach:** Practise questions and get feedback.
- **Code Companion:** Get help understanding, designing, and debugging code.
- **Summaries & Concept Maps:** Turn topics into concise notes and text-based mind maps.

### ⏱️ Focus & Productivity
- **Pomodoro Timer:** Adjustable focus and break durations with sound notifications.
- **Anti-Procrastination Hub:** Get quick challenges and motivational prompts to begin.
- **AI Task Shredder:** Break overwhelming tasks into smaller, actionable steps.

### 🎨 Personalisation
- Switch between study-friendly interface themes.
- Enter your Gemini API key through the app sidebar or configure it through Streamlit secrets or an environment variable.

## 🧰 Tech Stack

| Technology | Purpose |
| --- | --- |
| Python | Application logic |
| Streamlit | Web application interface |
| Google Gemini | AI-powered study assistance |
| OpenAI Python SDK | Gemini-compatible chat API integration |
| JavaScript | Embedded focus timer interactions |
| python-dotenv | Local environment configuration |

## ⚙️ Run Locally

### Prerequisites
- Python 3.8 or later
- A Google Gemini API key

### 1. Clone the repository

```bash
git clone https://github.com/malverishabh07-cyber/ai-study-buddy.git
cd ai-study-buddy
```

### 2. Create and activate a virtual environment

**Windows**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS / Linux**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

You can enter the key in the app sidebar. Alternatively, create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

You can also provide `GEMINI_API_KEY` through Streamlit secrets.

> **Security:** Never commit your API key or your `.env` file to Git.

### 5. Launch the app

```bash
streamlit run app.py
```

Streamlit will display a local address in your terminal, usually `http://localhost:8501`.

## 🌐 Featured Project

Explore **Synapz Mindflow**, another project in the portfolio:

[![Open Synapz Mindflow](https://img.shields.io/badge/Live%20App-Synapz%20Mindflow-7C3AED?style=for-the-badge&logo=vercel&logoColor=white)](https://synapz-mindflow.lovable.app)

This is a separate featured project, not a hosted deployment of AI Study Buddy.

## 📌 Repository

[View AI Study Buddy on GitHub](https://github.com/malverishabh07-cyber/ai-study-buddy)
