import streamlit as st
import streamlit.components.v1 as components
import os
from dotenv import load_dotenv
from study_buddy import GeminiStudyBuddy, STUDY_PERSONAS
from anti_procrastination import get_random_challenge, get_random_quote, break_down_task_with_ai
from document_parser import parse_uploaded_file
from openai import OpenAI
from themes import THEMES, get_theme_css

# Load environment variables if present
load_dotenv()

# Set up page configurations
st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---- Theme session state (must be set before CSS injection) ----
if "selected_theme" not in st.session_state:
    st.session_state.selected_theme = "🌙 Midnight Slate"

# Inject dynamic theme CSS immediately after page config
st.markdown(get_theme_css(THEMES[st.session_state.selected_theme]), unsafe_allow_html=True)

# ----------------- SIDEBAR SETUP -----------------
current_theme = THEMES[st.session_state.selected_theme]
_header_color = current_theme["--sidebar-header"]
st.sidebar.markdown(
    f"<h2 style='text-align:center;color:{_header_color};font-family:Outfit;font-weight:700;font-size:1.8rem;'>🎓 Study Buddy AI</h2>",
    unsafe_allow_html=True
)
st.sidebar.write("---")

# Helper to retrieve API key automatically from Streamlit Secrets or Environment
def get_effective_api_key() -> str:
    # 1. Check Streamlit Secrets (configured in Streamlit Cloud Secrets)
    try:
        if "GEMINI_API_KEY" in st.secrets and st.secrets["GEMINI_API_KEY"]:
            return str(st.secrets["GEMINI_API_KEY"]).strip()
    except Exception:
        pass
    
    # 2. Check Environment variable / .env file
    env_key = os.getenv("GEMINI_API_KEY", "")
    if env_key:
        return env_key.strip()
    
    # 3. Check custom override from session state if user entered it in settings
    if "custom_api_key" in st.session_state and st.session_state.custom_api_key:
        return str(st.session_state.custom_api_key).strip()
        
    return ""

api_key = get_effective_api_key()

# Selected Model Selection
model_choice = st.sidebar.selectbox(
    "🤖 Brain Model:",
    ["gemini-1.5-flash", "gemini-2.0-flash", "gemini-1.5-pro"],
    index=0,
    help="Select which AI model you'd like to talk to."
)

# Study Persona Selection
persona_choice = st.sidebar.selectbox(
    "🎯 Study Mode:",
    list(STUDY_PERSONAS.keys()),
    index=0,
    help="Socratic Tutor guides with questions, University Notes formats academic papers, Revision Notes creates flashcards, ELI5 simplifies."
)

st.sidebar.write("---")

# ⚙️ SETTINGS — Theme selector & Optional Custom Key
with st.sidebar.expander("⚙️ Settings & Customization", expanded=False):
    theme_names = list(THEMES.keys())
    current_idx = theme_names.index(st.session_state.selected_theme)
    chosen = st.selectbox(
        "🎨 UI Theme:",
        theme_names,
        index=current_idx,
        help="Switch between study-friendly colour themes."
    )
    theme_desc = THEMES[chosen]["description"]
    st.caption(f"_{theme_desc}_")
    if chosen != st.session_state.selected_theme:
        st.session_state.selected_theme = chosen
        st.rerun()

    st.write("---")
    custom_key = st.text_input(
        "🔑 Custom API Key (Optional Override):",
        value=st.session_state.get("custom_api_key", ""),
        type="password",
        help="Leave blank to use the built-in system key automatically."
    )
    if custom_key != st.session_state.get("custom_api_key", ""):
        st.session_state.custom_api_key = custom_key
        st.rerun()

st.sidebar.write("---")

# Embedded Focus Timer (Pomodoro Widget with Adjustable Bounds: 25-50m focus, 5-21m break)
pomodoro_html = """
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; text-align: center; color: #f8fafc; background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); padding: 16px; border-radius: 12px; border: 1px solid #334155; box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);">
  <h4 style="margin: 0 0 4px 0; font-size: 15px; font-weight: 600; color: #818cf8;">⏱️ Focus Timer</h4>
  <div style="font-size: 11px; color: #94a3b8; margin-bottom: 8px;" id="mode-text">Ready to study?</div>
  
  <div id="timer-display" style="font-size: 36px; font-weight: 700; margin-bottom: 8px; font-variant-numeric: tabular-nums; letter-spacing: -1px; color: #f8fafc;">25:00</div>
  
  <!-- Duration Adjusters (Focus 25-50m | Break 5-21m) -->
  <div style="display: flex; justify-content: space-around; align-items: center; background: rgba(0,0,0,0.2); padding: 5px 8px; border-radius: 8px; margin-bottom: 10px; font-size: 11px;">
    <div style="display: flex; align-items: center; gap: 4px;">
      <span style="color: #94a3b8;">Focus:</span>
      <button id="f-down" style="background: #334155; color: white; border: none; padding: 2px 6px; border-radius: 4px; cursor: pointer;">-</button>
      <span id="f-val" style="font-weight: 700; color: #818cf8; min-width: 26px;">25m</span>
      <button id="f-up" style="background: #334155; color: white; border: none; padding: 2px 6px; border-radius: 4px; cursor: pointer;">+</button>
    </div>
    
    <div style="display: flex; align-items: center; gap: 4px;">
      <span style="color: #94a3b8;">Break:</span>
      <button id="b-down" style="background: #334155; color: white; border: none; padding: 2px 6px; border-radius: 4px; cursor: pointer;">-</button>
      <span id="b-val" style="font-weight: 700; color: #22c55e; min-width: 26px;">5m</span>
      <button id="b-up" style="background: #334155; color: white; border: none; padding: 2px 6px; border-radius: 4px; cursor: pointer;">+</button>
    </div>
  </div>

  <div style="display: flex; justify-content: center; gap: 8px; margin-bottom: 8px;">
    <button id="start-btn" style="background: #6366f1; color: white; border: none; padding: 5px 14px; border-radius: 6px; cursor: pointer; font-size: 12px; font-weight: 600;">Start</button>
    <button id="pause-btn" style="background: #475569; color: white; border: none; padding: 5px 14px; border-radius: 6px; cursor: pointer; font-size: 12px; font-weight: 600; display: none;">Pause</button>
    <button id="reset-btn" style="background: #ef4444; color: white; border: none; padding: 5px 14px; border-radius: 6px; cursor: pointer; font-size: 12px; font-weight: 600;">Reset</button>
  </div>
  
  <div style="display: flex; justify-content: center; gap: 6px;">
    <button id="work-mode-btn" style="background: rgba(99, 102, 241, 0.2); color: #818cf8; border: 1px solid #818cf8; padding: 3px 8px; border-radius: 4px; cursor: pointer; font-size: 10px;">Focus Mode</button>
    <button id="break-mode-btn" style="background: transparent; color: #94a3b8; border: 1px solid #475569; padding: 3px 8px; border-radius: 4px; cursor: pointer; font-size: 10px;">Break Mode</button>
  </div>
</div>

<script>
  let focusMins = 25; // Bounds: min 25, max 50
  let breakMins = 5;  // Bounds: min 5, max 21
  
  let timerId = null;
  let timeLeft = focusMins * 60; 
  let isRunning = false;
  let currentMode = 'work'; 

  const display = document.getElementById('timer-display');
  const startBtn = document.getElementById('start-btn');
  const pauseBtn = document.getElementById('pause-btn');
  const resetBtn = document.getElementById('reset-btn');
  const workBtn = document.getElementById('work-mode-btn');
  const breakBtn = document.getElementById('break-mode-btn');
  const modeText = document.getElementById('mode-text');
  
  const fVal = document.getElementById('f-val');
  const bVal = document.getElementById('b-val');
  const fUp = document.getElementById('f-up');
  const fDown = document.getElementById('f-down');
  const bUp = document.getElementById('b-up');
  const bDown = document.getElementById('b-down');

  function updateDisplay() {
    const minutes = Math.floor(timeLeft / 60);
    const seconds = timeLeft % 60;
    display.textContent = `${minutes.toString().padStart(2, '0')}:${seconds.toString().padStart(2, '0')}`;
  }

  function playAlert() {
    try {
      const audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      const osc = audioCtx.createOscillator();
      const gain = audioCtx.createGain();
      osc.connect(gain);
      gain.connect(audioCtx.destination);
      
      osc.type = 'sine';
      osc.frequency.setValueAtTime(587.33, audioCtx.currentTime); // D5
      gain.gain.setValueAtTime(0.3, audioCtx.currentTime);
      
      osc.start();
      osc.stop(audioCtx.currentTime + 0.8);
    } catch(e) {
      console.log("Audio not allowed yet");
    }
  }

  function tick() {
    if (timeLeft > 0) {
      timeLeft--;
      updateDisplay();
    } else {
      clearInterval(timerId);
      timerId = null;
      isRunning = false;
      startBtn.style.display = 'inline-block';
      pauseBtn.style.display = 'none';
      playAlert();
      
      if (currentMode === 'work') {
        alert("Focus block completed! Take your break.");
        setBreakMode();
      } else {
        alert("Break over! Ready to focus again?");
        setWorkMode();
      }
    }
  }

  function startTimer() {
    if (!isRunning) {
      isRunning = true;
      timerId = setInterval(tick, 1000);
      startBtn.style.display = 'none';
      pauseBtn.style.display = 'inline-block';
      modeText.textContent = currentMode === 'work' ? "💪 Deep focus in progress" : "☕ Rest break active";
    }
  }

  function pauseTimer() {
    if (isRunning) {
      isRunning = false;
      clearInterval(timerId);
      timerId = null;
      startBtn.style.display = 'inline-block';
      pauseBtn.style.display = 'none';
      modeText.textContent = "Timer paused";
    }
  }

  function resetTimer() {
    pauseTimer();
    timeLeft = currentMode === 'work' ? focusMins * 60 : breakMins * 60;
    updateDisplay();
    modeText.textContent = currentMode === 'work' ? "Ready to focus!" : "Ready for a break!";
  }

  function setWorkMode() {
    pauseTimer();
    currentMode = 'work';
    timeLeft = focusMins * 60;
    modeText.textContent = "Ready to Focus!";
    modeText.style.color = "#818cf8";
    workBtn.style.background = "rgba(99, 102, 241, 0.2)";
    workBtn.style.borderColor = "#818cf8";
    workBtn.style.color = "#818cf8";
    breakBtn.style.background = "transparent";
    breakBtn.style.borderColor = "#475569";
    breakBtn.style.color = "#94a3b8";
    updateDisplay();
  }

  function setBreakMode() {
    pauseTimer();
    currentMode = 'break';
    timeLeft = breakMins * 60;
    modeText.textContent = "Take a break!";
    modeText.style.color = "#22c55e";
    breakBtn.style.background = "rgba(34, 197, 94, 0.2)";
    breakBtn.style.borderColor = "#22c55e";
    breakBtn.style.color = "#22c55e";
    workBtn.style.background = "transparent";
    workBtn.style.borderColor = "#475569";
    workBtn.style.color = "#94a3b8";
    updateDisplay();
  }

  // Adjusters
  fUp.addEventListener('click', () => {
    if (focusMins < 50) {
      focusMins += 5;
      if (focusMins > 50) focusMins = 50;
      fVal.textContent = focusMins + 'm';
      if (currentMode === 'work' && !isRunning) resetTimer();
    }
  });

  fDown.addEventListener('click', () => {
    if (focusMins > 25) {
      focusMins -= 5;
      if (focusMins < 25) focusMins = 25;
      fVal.textContent = focusMins + 'm';
      if (currentMode === 'work' && !isRunning) resetTimer();
    }
  });

  bUp.addEventListener('click', () => {
    if (breakMins < 21) {
      breakMins += 2;
      if (breakMins > 21) breakMins = 21;
      bVal.textContent = breakMins + 'm';
      if (currentMode === 'break' && !isRunning) resetTimer();
    }
  });

  bDown.addEventListener('click', () => {
    if (breakMins > 5) {
      breakMins -= 2;
      if (breakMins < 5) breakMins = 5;
      bVal.textContent = breakMins + 'm';
      if (currentMode === 'break' && !isRunning) resetTimer();
    }
  });

  startBtn.addEventListener('click', startTimer);
  pauseBtn.addEventListener('click', pauseTimer);
  resetBtn.addEventListener('click', resetTimer);
  workBtn.addEventListener('click', setWorkMode);
  breakBtn.addEventListener('click', setBreakMode);

  updateDisplay();
</script>
"""
with st.sidebar:
    components.html(pomodoro_html, height=215)

# ----------------- MAIN UI CONTENT -----------------
st.markdown("<h1 class='main-title'>🎓 AI Study Buddy</h1>", unsafe_allow_html=True)

# Real-World Student Perspective Banner
st.markdown("""
<div style="background: rgba(99, 102, 241, 0.08); border-left: 4px solid #6366f1; padding: 12px 18px; border-radius: 8px; margin-bottom: 20px;">
    <div style="font-style: italic; font-weight: 500; font-size: 0.98rem; color: #cbd5e1;">
        “AI is a powerhouse for learning, but only if you use it as a coach, not a crutch.”
    </div>
    <div style="font-size: 0.8rem; color: #818cf8; margin-top: 4px; font-weight: 600;">
        — Student Perspective · @with_virus · Clean, Distraction-Free & Hyper-Intelligent Learning Companion
    </div>
</div>
""", unsafe_allow_html=True)

# Application Tabs
tab1, tab2 = st.tabs(["💬 Study Chat & Notes Room", "🚀 Anti-Procrastination Hub"])

# Initialize session state variables
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_persona" not in st.session_state:
    st.session_state.current_persona = persona_choice
if "active_attachment" not in st.session_state:
    st.session_state.active_attachment = None
if "procrastination_challenge" not in st.session_state:
    st.session_state.procrastination_challenge = None
if "procrastination_quote" not in st.session_state:
    st.session_state.procrastination_quote = None
if "shredded_tasks" not in st.session_state:
    st.session_state.shredded_tasks = None

# Reset history if study mode changes
if st.session_state.current_persona != persona_choice:
    st.session_state.current_persona = persona_choice
    st.session_state.messages = [] # Reset messages to match new system prompt

# --- TAB 1: STUDY CHAT & NOTES ROOM ---
with tab1:
    col_header_left, col_header_right = st.columns([7, 3])
    with col_header_left:
        st.markdown(f"### Currently chatting in: **{persona_choice}**")
    with col_header_right:
        if st.button("🗑️ Clear Conversation", use_container_width=True):
            st.session_state.messages = []
            st.session_state.active_attachment = None
            st.rerun()

    # --- Document Uploader & Attachment Bar ---
    with st.expander("📎 Attach Study Document, Syllabus or Image (PDF, PPTX, Images)", expanded=False):
        uploaded_file = st.file_uploader(
            "Upload file to include in study prompt:",
            type=["pdf", "pptx", "ppt", "png", "jpg", "jpeg"],
            help="Upload lecture notes, syllabi, PDF chapters, or slides for instant AI notes & tutoring."
        )
        if uploaded_file is not None:
            file_bytes = uploaded_file.read()
            parsed = parse_uploaded_file(uploaded_file.name, file_bytes)
            st.session_state.active_attachment = parsed
            st.success(f"Loaded: {parsed['name']} ({parsed['preview']})")

    # Display Active Attachment Badge
    if st.session_state.active_attachment:
        att = st.session_state.active_attachment
        st.info(f"📎 **Attached Document Context Active:** `{att['name']}` ({att['preview']}) — Questions will cite this material!")

    # --- Voice Typing HTML5 Web Component ---
    voice_typing_html = """
    <div style="font-family: system-ui, sans-serif; background: rgba(15, 23, 42, 0.6); padding: 10px 14px; border-radius: 10px; border: 1px solid #334155; margin-bottom: 15px; display: flex; align-items: center; gap: 12px;">
      <button id="mic-btn" style="background: #6366f1; color: white; border: none; padding: 7px 14px; border-radius: 6px; cursor: pointer; font-weight: 600; font-size: 12px; display: flex; align-items: center; gap: 6px;">
        <span id="mic-icon">🎙️</span> <span id="mic-label">Voice Dictation</span>
      </button>
      
      <!-- Animated Soundwave Visualizer -->
      <div id="soundwave" style="display: none; align-items: center; gap: 3px; height: 18px;">
        <div style="width: 3px; height: 100%; background: #06b6d4; animation: wave 0.8s infinite ease-in-out;"></div>
        <div style="width: 3px; height: 60%; background: #818cf8; animation: wave 0.8s infinite ease-in-out 0.2s;"></div>
        <div style="width: 3px; height: 100%; background: #6366f1; animation: wave 0.8s infinite ease-in-out 0.4s;"></div>
        <div style="width: 3px; height: 40%; background: #22c55e; animation: wave 0.8s infinite ease-in-out 0.1s;"></div>
      </div>
      
      <div id="transcript-box" style="font-size: 12px; color: #94a3b8; flex-grow: 1; overflow: hidden; white-space: nowrap; text-overflow: ellipsis;">
        Click microphone to dictate notes or ask a question verbally...
      </div>
    </div>

    <style>
      @keyframes wave {
        0%, 100% { transform: scaleY(0.3); }
        50% { transform: scaleY(1); }
      }
    </style>

    <script>
      const micBtn = document.getElementById('mic-btn');
      const micLabel = document.getElementById('mic-label');
      const soundwave = document.getElementById('soundwave');
      const transcriptBox = document.getElementById('transcript-box');

      const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
      
      if (!SpeechRecognition) {
        transcriptBox.textContent = "⚠️ Web Speech API not supported in this browser (Use Chrome or Edge for voice typing).";
        micBtn.disabled = true;
        micBtn.style.opacity = 0.5;
      } else {
        const recognition = new SpeechRecognition();
        recognition.continuous = false;
        recognition.interimResults = true;
        let isListening = false;

        recognition.onstart = () => {
          isListening = true;
          micLabel.textContent = "Listening...";
          micBtn.style.background = "#ef4444";
          soundwave.style.display = "flex";
          transcriptBox.textContent = "Listening... Speak now.";
        };

        recognition.onresult = (event) => {
          let transcript = "";
          for (let i = event.resultIndex; i < event.results.length; i++) {
            transcript += event.results[i][0].transcript;
          }
          transcriptBox.textContent = "🗣️ " + transcript;
          navigator.clipboard.writeText(transcript);
        };

        recognition.onerror = (event) => {
          transcriptBox.textContent = "Error: " + event.error;
          stopListening();
        };

        recognition.onend = () => {
          stopListening();
        };

        function stopListening() {
          isListening = false;
          micLabel.textContent = "Voice Dictation";
          micBtn.style.background = "#6366f1";
          soundwave.style.display = "none";
        }

        micBtn.addEventListener('click', () => {
          if (!isListening) {
            recognition.start();
          } else {
            recognition.stop();
          }
        });
      }
    </script>
    """
    components.html(voice_typing_html, height=55)

    # Display Welcome Intro if history empty
    if len(st.session_state.messages) == 0:
        welcome_intro = {
            "Socratic Tutor 🎓": "Hi there! I am your Socratic Tutor. Instead of giving direct answers, I will guide you with questions to build deep understanding. What topic are we exploring today?",
            "🏛️ University Style Notes Maker": "Welcome! Paste your lecture topics, syllabus guidelines, or study questions below. I will construct structured, academic university-grade notes complete with definitions, theoretical formulas, and model exam Q&A answers.",
            "⚡ Revision Notes Maker": "Hello! I am your Revision Coach. Give me any complex subject or document, and I will produce high-yield bullet summaries, cheat-sheet tables, mnemonics, and flashcard quizzes!",
            "Explain Like I'm 5 👶": "Hello! I explain tough topics using clear analogies and zero jargon. What tricky concept should I break down for you?",
            "Exam Prep Coach 🏆": "Welcome! I am your Exam Coach. Tell me the subject you are revising for, and let's start a practice test!",
            "Code Companion 💻": "Hey! Drop your code, syntax questions, or technical concepts below, and let's build clean solutions.",
            "Summarizer & Concept Mapper 🗺️": "Welcome! Paste your materials or upload a PDF/PPTX above, and I will craft structured summaries and conceptual maps."
        }
        intro_msg = welcome_intro.get(persona_choice, "Hello! I am your AI Study Buddy. Ask me anything!")
        with st.chat_message("assistant", avatar="🎓"):
            st.markdown(intro_msg)

    # Draw Chat History
    for msg in st.session_state.messages:
        avatar = "🧑‍🎓" if msg["role"] == "user" else "🎓"
        with st.chat_message(msg["role"], avatar=avatar):
            content = msg["content"]
            if isinstance(content, dict) and "text" in content:
                st.markdown(content["text"])
            else:
                st.markdown(str(content))

    # User Chat Input
    user_query = st.chat_input("Ask a question, request university notes, or dictate a topic...")

    if user_query:
        # Prepend document context if present
        if st.session_state.active_attachment:
            att = st.session_state.active_attachment
            if att["type"] == "image":
                payload_content = {
                    "text": f"{att['text']}\n\nUser Question: {user_query}",
                    "image_url": att["data_url"]
                }
                display_text = f"📎 [Image Attached: {att['name']}]\n\n{user_query}"
            else:
                payload_content = f"{att['text']}\n\nUser Prompt: {user_query}"
                display_text = f"📎 [Document Attached: {att['name']}]\n\n{user_query}"
        else:
            payload_content = user_query
            display_text = user_query

        # Render user message
        with st.chat_message("user", avatar="🧑‍🎓"):
            st.markdown(display_text)
        
        st.session_state.messages.append({"role": "user", "content": payload_content})

        # Check API Key
        if not api_key:
            with st.chat_message("assistant", avatar="🎓"):
                st.error("🔑 API Key Missing! Please enter your Google Gemini API Key in the left sidebar.")
        else:
            with st.chat_message("assistant", avatar="🎓"):
                response_placeholder = st.empty()
                full_response = ""

                try:
                    buddy = GeminiStudyBuddy(api_key=api_key, model=model_choice)
                    stream = buddy.get_chat_response_stream(
                        messages=st.session_state.messages,
                        persona=persona_choice
                    )

                    for chunk in stream:
                        full_response += chunk
                        response_placeholder.markdown(full_response + "▌")

                    response_placeholder.markdown(full_response)
                    st.session_state.messages.append({"role": "assistant", "content": full_response})

                except Exception as e:
                    st.error(f"❌ API Error: {str(e)}")
                    st.info("Tip: Check your API key and network connection.")

# --- TAB 2: ANTI-PROCRASTINATION HUB ---
with tab2:
    st.markdown("## 🚀 Anti-Procrastination Center")
    st.markdown("Stuck, overwhelmed, or scrolling social media? Use these focus tools to start immediately.")
    st.write("---")

    col_panic, col_shred = st.columns([1, 1], gap="large")

    with col_panic:
        st.markdown("### 🚨 The Panic Start Button")
        st.markdown("Click this if you have zero motivation to study. It gives you a low-friction 5-minute micro-challenge.")

        if st.button("🔴 PANIC BUTTON: Help Me Start!", type="primary", use_container_width=True):
            st.session_state.procrastination_challenge = get_random_challenge()
            st.session_state.procrastination_quote = get_random_quote()

        if st.session_state.procrastination_challenge:
            challenge = st.session_state.procrastination_challenge
            quote = st.session_state.procrastination_quote

            st.markdown(f"""
            <div class="panic-card">
                <div class="panic-title">{challenge['title']}</div>
                <div class="panic-description">{challenge['description']}</div>
                <div class="quote-card">{quote}</div>
            </div>
            """, unsafe_allow_html=True)
            st.balloons()

    with col_shred:
        st.markdown("### ⚡ AI Task Shredder")
        st.markdown("Big tasks cause friction. Put in a daunting task and let AI chop it into 3 microscopic steps.")

        task_input = st.text_input("Enter the giant task you are avoiding:", placeholder="e.g. Write chemistry report, study chapter 4")

        if st.button("Chop It Up! 🪓", use_container_width=True):
            if not task_input.strip():
                st.warning("Please type in a task description first!")
            else:
                with st.spinner("Breaking it down into microscopic steps..."):
                    dummy_client = OpenAI(
                        api_key=api_key,
                        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
                    ) if api_key else None

                    breakdown = break_down_task_with_ai(
                        client=dummy_client,
                        task_description=task_input,
                        model=model_choice
                    )
                    st.session_state.shredded_tasks = breakdown

        if st.session_state.shredded_tasks:
            st.markdown("#### 🎯 Your Micro-Task Action Checklist:")
            st.markdown(st.session_state.shredded_tasks)
