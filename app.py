import streamlit as st
import streamlit.components.v1 as components
import os
from dotenv import load_dotenv
from study_buddy import GeminiStudyBuddy, STUDY_PERSONAS
from anti_procrastination import get_random_challenge, get_random_quote, break_down_task_with_ai
from openai import OpenAI

# Load environment variables if present
load_dotenv()

# Set up page configurations
st.set_page_config(
    page_title="AI Study Buddy",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom Styling for modern dark-themed aesthetics and glassmorphism
st.markdown("""
<style>
    /* Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700&family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');
    
    /* Global font override */
    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }
    
    /* Header Gradient Style */
    .main-title {
        font-family: 'Outfit', sans-serif;
        font-size: 2.8rem;
        font-weight: 700;
        background: linear-gradient(135deg, #6366f1 0%, #06b6d4 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.1rem;
        margin-top: -1rem;
    }
    
    .main-subtitle {
        color: #94a3b8;
        font-size: 1.1rem;
        margin-bottom: 2rem;
        font-weight: 400;
    }

    /* Cards */
    .panic-card {
        background: linear-gradient(135deg, rgba(99, 102, 241, 0.1) 0%, rgba(6, 182, 212, 0.05) 100%);
        border: 1px solid rgba(99, 102, 241, 0.2);
        padding: 25px;
        border-radius: 16px;
        margin-top: 15px;
        margin-bottom: 15px;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    }
    
    .panic-title {
        color: #818cf8;
        font-size: 1.4rem;
        font-weight: 700;
        margin-bottom: 10px;
        display: flex;
        align-items: center;
        gap: 8px;
    }
    
    .panic-description {
        color: #f1f5f9;
        font-size: 1.05rem;
        line-height: 1.6;
        margin-bottom: 20px;
    }
    
    .quote-card {
        border-left: 4px solid #06b6d4;
        background: rgba(6, 182, 212, 0.05);
        padding: 15px;
        border-radius: 0 12px 12px 0;
        font-style: italic;
        color: #cbd5e1;
        margin-top: 15px;
    }

    /* Floating visual adjustments */
    div[data-testid="stSidebar"] {
        background-color: #0f172a;
        border-right: 1px solid #1e293b;
    }
    
    .stButton>button {
        border-radius: 8px;
        transition: all 0.2s ease-in-out;
    }
    
    .stButton>button:hover {
        transform: translateY(-1px);
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
</style>
""", unsafe_allow_html=True)

# ----------------- SIDEBAR SETUP -----------------
st.sidebar.markdown("<h2 style='text-align: center; color: #818cf8; font-family: Outfit; font-weight: 700; font-size: 1.8rem;'>🎓 Study Buddy AI</h2>", unsafe_allow_html=True)
st.sidebar.write("---")

# Retrieve API Key from environment or session state
default_api_key = os.getenv("GEMINI_API_KEY", "")
api_key = st.sidebar.text_input("🔑 Google Gemini API Key:", value=default_api_key, type="password", help="Enter your Gemini API key from Google AI Studio. Safe, not stored permanently.")

# Selected Model Selection
model_choice = st.sidebar.selectbox(
    "🤖 Brain Model:",
    ["gemini-1.5-flash", "gemini-2.5-flash", "gemini-1.5-pro"],
    index=0,
    help="Select which AI model you'd like to talk to. Flash models are quick; Pro model is extra detailed."
)

# Study Persona Selection
persona_choice = st.sidebar.selectbox(
    "🎯 Study Mode:",
    list(STUDY_PERSONAS.keys()),
    index=0,
    help="Socratic Tutor asks questions to guide you, ELI5 simplifies, Exam Prep quizzes you, Summarizer creates maps."
)

st.sidebar.write("---")

# Embedded Focus Timer (Pomodoro Widget)
pomodoro_html = """
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif; text-align: center; color: #f8fafc; background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%); padding: 18px; border-radius: 12px; border: 1px solid #334155; box-shadow: 0 4px 6px -1px rgb(0 0 0 / 0.1);">
  <h4 style="margin: 0 0 5px 0; font-size: 15px; font-weight: 600; color: #818cf8;">⏱️ Focus Timer</h4>
  <div style="font-size: 11px; color: #94a3b8; margin-bottom: 12px;" id="mode-text">Ready to study?</div>
  
  <div id="timer-display" style="font-size: 38px; font-weight: 700; margin-bottom: 12px; font-variant-numeric: tabular-nums; letter-spacing: -1px; color: #f8fafc;">25:00</div>
  
  <div style="display: flex; justify-content: center; gap: 8px; margin-bottom: 10px;">
    <button id="start-btn" style="background: #6366f1; color: white; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 13px; font-weight: 500; transition: all 0.2s;">Start</button>
    <button id="pause-btn" style="background: #475569; color: white; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 13px; font-weight: 500; display: none;">Pause</button>
    <button id="reset-btn" style="background: #ef4444; color: white; border: none; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 13px; font-weight: 500;">Reset</button>
  </div>
  
  <div style="display: flex; justify-content: center; gap: 5px; margin-top: 12px;">
    <button id="work-btn" style="background: rgba(99, 102, 241, 0.2); color: #818cf8; border: 1px solid #818cf8; padding: 3px 6px; border-radius: 4px; cursor: pointer; font-size: 10px;">25m Focus</button>
    <button id="break-btn" style="background: transparent; color: #94a3b8; border: 1px solid #475569; padding: 3px 6px; border-radius: 4px; cursor: pointer; font-size: 10px;">5m Break</button>
  </div>
</div>

<script>
  let timerId = null;
  let timeLeft = 25 * 60; 
  let isRunning = false;
  let currentMode = 'work'; 

  const display = document.getElementById('timer-display');
  const startBtn = document.getElementById('start-btn');
  const pauseBtn = document.getElementById('pause-btn');
  const resetBtn = document.getElementById('reset-btn');
  const workBtn = document.getElementById('work-btn');
  const breakBtn = document.getElementById('break-btn');
  const modeText = document.getElementById('mode-text');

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
      osc.frequency.setValueAtTime(523.25, audioCtx.currentTime); // C5
      gain.gain.setValueAtTime(0.3, audioCtx.currentTime);
      
      osc.start();
      osc.stop(audioCtx.currentTime + 0.6);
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
        alert("Focus block completed! Take a 5-minute break.");
        setBreakMode();
      } else {
        alert("Break over! Ready to focus?");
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
      modeText.textContent = currentMode === 'work' ? "💪 Focus mode active" : "☕ Chill break active";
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
    timeLeft = currentMode === 'work' ? 25 * 60 : 5 * 60;
    updateDisplay();
    modeText.textContent = currentMode === 'work' ? "Time to Focus!" : "Take a break!";
  }

  function setWorkMode() {
    pauseTimer();
    currentMode = 'work';
    timeLeft = 25 * 60;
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
    timeLeft = 5 * 60;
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

  startBtn.addEventListener('click', startTimer);
  pauseBtn.addEventListener('click', pauseTimer);
  resetBtn.addEventListener('click', resetTimer);
  workBtn.addEventListener('click', setWorkMode);
  breakBtn.addEventListener('click', setBreakMode);

  updateDisplay();
</script>
"""
with st.sidebar:
    components.html(pomodoro_html, height=190)

# ----------------- MAIN UI CONTENT -----------------
st.markdown("<h1 class='main-title'>🎓 AI Study Buddy</h1>", unsafe_allow_html=True)
st.markdown("<p class='main-subtitle'>A modern learning chat & anti-procrastination toolkit designed for student success.</p>", unsafe_allow_html=True)

# Application Tabs
tab1, tab2 = st.tabs(["💬 Study Chat Room", "🚀 Anti-Procrastination Hub"])

# Initialize session state variables
if "messages" not in st.session_state:
    st.session_state.messages = []
if "current_persona" not in st.session_state:
    st.session_state.current_persona = persona_choice
if "procrastination_challenge" not in st.session_state:
    st.session_state.procrastination_challenge = None
if "procrastination_quote" not in st.session_state:
    st.session_state.procrastination_quote = None
if "shredded_tasks" not in st.session_state:
    st.session_state.shredded_tasks = None

# If study mode changes, alert or clear chat to prevent mixing context
if st.session_state.current_persona != persona_choice:
    st.session_state.current_persona = persona_choice
    st.session_state.messages = [] # Reset messages to match new system instructions

# --- TAB 1: STUDY CHAT ROOM ---
with tab1:
    col_header_left, col_header_right = st.columns([8, 2])
    with col_header_left:
        st.markdown(f"### Currently chatting in: **{persona_choice}** mode")
    with col_header_right:
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.messages = []
            st.rerun()
            
    # Display Welcome Message if no history
    if len(st.session_state.messages) == 0:
        welcome_intro = {
            "Socratic Tutor 🎓": "Hi there! I am your Socratic Tutor. Instead of giving you answers directly, I will ask guiding questions to help you figure them out. What subject are we digging into today?",
            "Explain Like I'm 5 👶": "Hello! I explain tough topics using easy analogies and fun stories. What tricky concept should I break down for you?",
            "Exam Prep Coach 🏆": "Welcome! I am your Exam Coach. Tell me the subject you are preparing for, and let's start a practice quiz! Ready to test your knowledge?",
            "Code Companion 💻": "Hey! I'm your coding mentor. Drop your code, syntax questions, or design problems below, and let's work through them step-by-step.",
            "Summarizer & Concept Mapper 🗺️": "Welcome! Paste your articles, notes, or paragraphs here, and I will draw up a high-level summary and ASCII connection maps."
        }
        intro_msg = welcome_intro.get(persona_choice, "Hello! I am your Study Buddy. Ask me anything!")
        with st.chat_message("assistant", avatar="🎓"):
            st.markdown(intro_msg)
            
    # Draw existing chat history
    for msg in st.session_state.messages:
        avatar = "🧑‍🎓" if msg["role"] == "user" else "🎓"
        with st.chat_message(msg["role"], avatar=avatar):
            st.markdown(msg["content"])
            
    # User Input
    user_query = st.chat_input("Ask a question about your study material...")
    
    if user_query:
        # Render user message
        with st.chat_message("user", avatar="🧑‍🎓"):
            st.markdown(user_query)
        st.session_state.messages.append({"role": "user", "content": user_query})
        
        # Check API Key
        if not api_key:
            with st.chat_message("assistant", avatar="🎓"):
                st.error("🔑 API Key Missing! Please enter your Google Gemini API Key in the left sidebar to generate responses.")
        else:
            # Process AI Stream
            with st.chat_message("assistant", avatar="🎓"):
                # Initial placeholder
                response_placeholder = st.empty()
                full_response = ""
                
                try:
                    # Construct client and call response stream
                    buddy = GeminiStudyBuddy(api_key=api_key, model=model_choice)
                    
                    # Stream generator
                    stream = buddy.get_chat_response_stream(
                        messages=[{"role": m["role"], "content": m["content"]} for m in st.session_state.messages],
                        persona=persona_choice
                    )
                    
                    for chunk in stream:
                        full_response += chunk
                        response_placeholder.markdown(full_response + "▌")
                    
                    response_placeholder.markdown(full_response)
                    # Save response to history
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                    
                except Exception as e:
                    st.error(f"❌ API Error: {str(e)}")
                    st.info("Tip: Double-check your API key and network connection. Ensure you selected a valid model.")

# --- TAB 2: ANTI-PROCRASTINATION HUB ---
with tab2:
    st.markdown("## 🚀 Anti-Procrastination Center")
    st.markdown("Stuck, overwhelmed, or scrolling social media? Use these tools to get you into a state of flow immediately.")
    st.write("---")
    
    col_panic, col_shred = st.columns([1, 1], gap="large")
    
    with col_panic:
        st.markdown("### 🚨 The Panic Start Button")
        st.markdown("Click this button if you have zero motivation to study. It will give you a tiny, fun micro-challenge that takes less than 5 minutes to break the resistance.")
        
        if st.button("🔴 PANIC BUTTON: Help Me Start!", type="primary", use_container_width=True):
            st.session_state.procrastination_challenge = get_random_challenge()
            st.session_state.procrastination_quote = get_random_quote()
            
        if st.session_state.procrastination_challenge:
            challenge = st.session_state.procrastination_challenge
            quote = st.session_state.procrastination_quote
            
            # Render Challenge Box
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
        st.markdown("Big tasks cause mental friction, leading to procrastination. Put in a massive task (e.g. 'Study for Calculus') and let AI chop it into ridiculously easy baby-steps.")
        
        task_input = st.text_input("Enter the giant task you are avoiding:", placeholder="e.g. Write biology lab report, read chapter 4 of history textbook")
        
        if st.button("Chop It Up! 🪓", use_container_width=True):
            if not task_input.strip():
                st.warning("Please type in a task description first!")
            else:
                with st.spinner("Breaking it down into microscopic steps..."):
                    # Check if API Key is available
                    if not api_key:
                        st.info("💡 Hint: Using a local fallback task breakdown since API key is missing. Enter a Gemini API Key in the sidebar for personalized AI breakdowns!")
                        # Use fallback client
                        dummy_client = None
                    else:
                        dummy_client = OpenAI(
                            api_key=api_key,
                            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
                        )
                    
                    breakdown = break_down_task_with_ai(
                        client=dummy_client,
                        task_description=task_input,
                        model=model_choice
                    )
                    st.session_state.shredded_tasks = breakdown
                    
        if st.session_state.shredded_tasks:
            st.markdown("#### 🎯 Your Micro-Task Action Checklist:")
            st.markdown(st.session_state.shredded_tasks)
            st.info("Tip: Start with Step 1. Just do Step 1. You don't have to do the rest right now!")
