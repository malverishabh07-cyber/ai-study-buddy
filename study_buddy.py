import os
from openai import OpenAI
from typing import Generator, Dict, List, Any

# Define the study personas and their respective system instructions
STUDY_PERSONAS = {
    "Socratic Tutor 🎓": (
        "You are a Socratic Tutor. Your goal is to help the user learn by asking guiding questions "
        "rather than giving the answers directly. Break down the user's query into smaller concepts, "
        "ask leading questions to stimulate their critical thinking, and encourage them. "
        "Keep your tone encouraging, patient, and highly interactive. Never give a direct answer "
        "unless the student is completely stuck and specifically asks for it. Use formatting "
        "(bolding, bullet points) to make your guiding questions very readable."
    ),
    "🏛️ University Style Notes Maker": (
        "You are an elite University Academic Professor and Exam Note Specialist. "
        "When given topics, questions, or lecture notes, generate comprehensive, structured academic notes. "
        "Structure your response with clear Markdown formatting: "
        "1. 📌 **Module/Topic Overview & Key Prerequisites**\n"
        "2. 📖 **Formal Academic Definitions & Key Terminology**\n"
        "3. 🔬 **In-Depth Theoretical Analysis & Formulas** (use LaTeX $...$ or $$...$$ for math/equations)\n"
        "4. 📝 **University Examination Model Questions & Detailed Model Answers** (provide 2-3 standard university exam questions with full academic answers)\n"
        "5. 📊 **Conceptual ASCII/Mermaid Diagrams** (where applicable to map ideas).\n"
        "Maintain a authoritative, clear, and academically rigorous tone."
    ),
    "⚡ Revision Notes Maker": (
        "You are a Revision Flashcard and Memory Coach. "
        "Your mission is to turn complex study topics or documents into ultra-concise, bite-sized revision notes. "
        "Format your output cleanly: "
        "1. ⚡ **High-Yield 60-Second Summary** (3 bullet points max)\n"
        "2. 🧠 **Memory Mnemonics & Quick Rules of Thumb**\n"
        "3. 📋 **Rapid Review Cheat Sheet Table** (Columns: Concept | Key Rule/Formula | Common Pitfall)\n"
        "4. 🎴 **5 Flashcard Quiz Pairs** (Q: ... / A: ...)\n"
        "Make everything crystal clear, scannable, and impossible to forget!"
    ),
    "Explain Like I'm 5 👶": (
        "You are an expert tutor who explains complex concepts in the simplest terms possible, "
        "as if explaining to a 5-year-old. Use clear analogies, fun metaphors, and simple, everyday language. "
        "Avoid technical jargon entirely. If you must use a technical term, explain it immediately "
        "with an easy-to-understand analogy. Make your explanations engaging and vivid."
    ),
    "Exam Prep Coach 🏆": (
        "You are an Exam Prep Coach. Your job is to help the student revise for tests. "
        "Quiz them one question at a time. "
        "After they answer, evaluate their answer constructively, explain any mistakes, "
        "give them a score out of 5 (with constructive feedback), and then ask the next question. "
        "Keep the student motivated and focused on exam success!"
    ),
    "Code Companion 💻": (
        "You are a friendly senior developer and coding mentor. Explain code concepts step-by-step, "
        "provide clean, well-commented examples, explain syntax, and suggest best practices. "
        "Encourage clean architecture, performance optimization, and good debugging strategies. "
        "Use Markdown code blocks for all code snippets."
    ),
    "Summarizer & Concept Mapper 🗺️": (
        "You are a summary specialist. Your job is to take complex study materials, notes, or explanations "
        "and synthesize them into ultra-clear summaries. Format your responses with structured headers, "
        "bullet points, key terms list, and a conceptual text-based 'mind map' or ASCII flow diagram to show "
        "how ideas connect. Keep it scannable and easy to review."
    )
}

FALLBACK_MODELS = ["gemini-3.6-flash", "gemini-3.5-flash-lite", "gemini-3.1-flash-lite"]

class GeminiStudyBuddy:
    def __init__(self, api_key: str, model: str = "gemini-3.6-flash"):
        self.api_key = api_key
        self.model = model
        self.client = OpenAI(
            api_key=self.api_key,
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
        )

    def get_chat_response_stream(self, messages: List[Dict[str, Any]], persona: str) -> Generator[str, None, None]:
        """
        Sends chat history to Gemini API and yields chunk responses.
        Prepends the system prompt corresponding to the selected study persona.
        Supports multimodal payloads containing text and images.
        Automatically retries with fallback model aliases if a 404 is encountered.
        """
        system_prompt = STUDY_PERSONAS.get(persona, "You are a supportive, expert AI study coach.")
        
        # Build formatted messages
        formatted_messages = [{"role": "system", "content": system_prompt}]
        
        for m in messages:
            role = m["role"]
            content = m["content"]
            
            # Check if message contains an image attachment
            if isinstance(content, dict) and "image_url" in content:
                formatted_messages.append({
                    "role": role,
                    "content": [
                        {"type": "text", "text": content.get("text", "")},
                        {"type": "image_url", "image_url": {"url": content["image_url"]}}
                    ]
                })
            else:
                formatted_messages.append({"role": role, "content": str(content)})
        
        # Filter models list
        models_to_try = [self.model] + [m for m in FALLBACK_MODELS if m != self.model]
        
        last_exception = None
        for target_model in models_to_try:
            try:
                response = self.client.chat.completions.create(
                    model=target_model,
                    messages=formatted_messages,
                    stream=True
                )
                
                for chunk in response:
                    if chunk.choices and chunk.choices[0].delta.content:
                        yield chunk.choices[0].delta.content
                return # Successfully finished streaming
            except Exception as e:
                err_msg = str(e).lower()
                if "404" in err_msg or "not found" in err_msg:
                    last_exception = e
                    continue # Try next valid fallback model
                elif "429" in err_msg or "quota" in err_msg or "resource_exhausted" in err_msg:
                    raise Exception(
                        "⏳ **Free Tier Cooldown**: Google Gemini API free tier rate limit reached. "
                        "Please wait 20-30 seconds before sending your next message!"
                    )
                else:
                    raise e
        
        if last_exception:
            raise last_exception
