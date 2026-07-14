import random
from openai import OpenAI
from typing import List

# List of rapid, low-friction challenges to get students started
PROCRASTINATION_CHALLENGES = [
    {
        "title": "⏱️ The 2-Minute Rule",
        "description": "Pick the task you've been avoiding. Set a timer for exactly 2 minutes. Work on it until the timer rings. You have full permission to stop when the timer ends. (Hint: Usually, once you start, it's easier to keep going!)"
    },
    {
        "title": "📱 Phone Jail",
        "description": "Put your phone in another room, in a drawer, or at least 10 feet away from you. Set a timer for 15 minutes and study with 100% focus. No looking at notifications!"
    },
    {
        "title": "✍️ Just One Sentence",
        "description": "Open your notes or textbook and write down exactly one sentence summarizing the core topic you are studying. Just one. Once written, see if you feel like writing another."
    },
    {
        "title": "🧘 3-Breath Reset",
        "description": "Stand up, stretch your arms high, take 3 slow, deep belly breaths. Drink a glass of water, and then read just one paragraph of your study material."
    },
    {
        "title": "🧹 Desktop Cleanup (60s)",
        "description": "Spend the next 60 seconds clearing everything off your desk except your textbook, notepad, or document. Clutter in space is clutter in mind!"
    },
    {
        "title": "🦆 Rubber Ducking",
        "description": "Explain the concept you find most confusing to an imaginary rubber duck, your pet, or an object in your room out loud for 1 minute. It forces your brain to organize the thoughts."
    },
    {
        "title": "🚀 The 5-4-3-2-1 Go!",
        "description": "Count down out loud: 5, 4, 3, 2, 1. The moment you hit 1, open your study book or document immediately without thinking about it. Make it a reflex!"
    }
]

# Curated motivational study quotes
MOTIVATIONAL_QUOTES = [
    "\"The secret of getting ahead is getting started.\" — Mark Twain",
    "\"You don't have to be great to start, but you have to start to be great.\" — Zig Ziglar",
    "\"Amateurs sit and wait for inspiration, the rest of us just get up and go to work.\" — Stephen King",
    "\"Procrastination is the art of keeping up with yesterday.\" — Don Marquis",
    "\"Focus on progress, not perfection.\"",
    "\"It always seems impossible until it's done.\" — Nelson Mandela",
    "\"Your future self will thank you for what you do today.\"",
    "\"Action is the foundational key to all success.\" — Pablo Picasso"
]

def get_random_challenge() -> dict:
    """Returns a random focus challenge."""
    return random.choice(PROCRASTINATION_CHALLENGES)

def get_random_quote() -> str:
    """Returns a random motivational quote."""
    return random.choice(MOTIVATIONAL_QUOTES)

def break_down_task_with_ai(client: OpenAI, task_description: str, model: str) -> str:
    """
    Uses Gemini (via OpenAI client) to break a large, intimidating study task 
    into 3 to 5 microscopic, non-threatening steps.
    """
    prompt = (
        f"The user is procrastinating on this task: '{task_description}'.\n"
        "Your goal is to break this task down into 3-5 microscopic, ridiculously easy steps. "
        "The first step should require almost zero brain power (e.g., 'Open the document', 'Find a pen'). "
        "Explain it in a friendly, supportive, and encouraging tone. Use a checklist formatting.\n"
        "Keep your output brief, under 150 words total, and make it feel very doable."
    )
    
    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are an anti-procrastination coach who helps students overcome resistance by breaking tasks into tiny steps."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=300,
            temperature=0.7
        )
        return response.choices[0].message.content
    except Exception as e:
        return (
            f"⚠️ Could not connect to Gemini API to break down the task: {str(e)}\n\n"
            "Here is a generic breakdown you can use:\n"
            "1. **Locate your materials**: Open your book or file.\n"
            "2. **Write one line**: Just write the header or title.\n"
            "3. **Focus for 5 minutes**: Set a short timer and do just a tiny bit of work."
        )
