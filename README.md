# 🎓 AI Study Buddy

AI Study Buddy is a modern, responsive, and beginner-friendly study assistant web application built with **Streamlit** and powered by **Google Gemini** models using the OpenAI-compatible chat SDK.

It is designed to help students learn effectively, manage focus times, and beat study resistance/procrastination using scientific methods.

## ✨ Features

1. **💬 Study Chat Room (ChatGPT Style)**:
   - Modern chat bubbles with streaming response generation.
   - **Socratic Tutor**: Guides you with questions rather than giving direct answers.
   - **ELI5 Mode**: Simplifies complex terms into child-friendly analogies.
   - **Exam Prep Coach**: Quizzes you on any subject, scores your responses, and gives feedback.
   - **Code Companion**: Helps you design, code, debug, and learn best practices.
   - **Summarizer & Concept Mapper**: Generates summary points and ASCII mind maps.
2. **⏱️ Sidebar Focus Pomodoro**:
   - A non-blocking, smooth Javascript-based Pomodoro timer directly inside the sidebar.
   - Custom work (25m) and break (5m) settings with sound notifications when completed.
3. **🚨 Anti-Procrastination Hub**:
   - **The Panic Button**: Generates rapid, low-resistance micro-challenges and motivational quotes to get you started in under 5 minutes.
   - **AI Task Shredder**: Input any overwhelming task (e.g. "Study for Biology midterm") and let Gemini break it down into 3-5 ridiculously simple baby steps (lowering activation energy).

---

## 🛠️ Setup & Installation

### Prerequisite: Python
Make sure you have Python 3.8 or higher installed on your computer.

### Step 1: Clone or Open Project Directory
Navigate to the project directory:
```bash
cd "C:\Users\MALVE MITALI\.gemini\antigravity\scratch\ai_study_buddy"
```
> [!TIP]
> If you are using the Antigravity IDE, we highly recommend setting this folder (`C:\Users\MALVE MITALI\.gemini\antigravity\scratch\ai_study_buddy`) as your active workspace.

### Step 2: Install Dependencies
Install all the required python packages from `requirements.txt`:
```bash
pip install -r requirements.txt
```

### Step 3: Set Up Your Gemini API Key
To query the AI, you need a free Gemini API key.
1. Visit [Google AI Studio](https://aistudio.google.com/) and click **Get API Key**.
2. Copy your key.
3. You can set it in two ways:
   - **Option A**: Input the key directly inside the app's sidebar when it runs (great for security/quick testing).
   - **Option B**: Create a `.env` file in the project folder with your key:
     ```env
     GEMINI_API_KEY=your_actual_api_key_here
     ```

---

## 🚀 Running the Application

Launch the Streamlit web application by running:
```bash
streamlit run app.py
```

Streamlit will compile and launch the application in your default web browser (usually at `http://localhost:8501`).

Enjoy your study sessions! 🎓
