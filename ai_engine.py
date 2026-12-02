"""
AI Study Planner - Intelligence Engine
Provides dual AI capabilities:
1. Built-in Smart Study AI Engine (Zero-setup, works offline & free)
2. Optional Google Gemini API integration (for open-ended advanced AI tutoring)
"""

import re
import random
import datetime
from typing import Dict, Any, Tuple, Optional
import requests

# Predefined Motivational Messages
MOTIVATIONAL_QUOTES = [
    {
        "quote": "Small daily efforts lead to big results over time. Keep going!",
        "author": "Study Wisdom"
    },
    {
        "quote": "You don't have to be great to start, but you have to start to be great.",
        "author": "Zig Ziglar"
    },
    {
        "quote": "Believe you can and you're halfway there. Focus on one topic at a time.",
        "author": "Theodore Roosevelt"
    },
    {
        "quote": "It always seems impossible until it's done. Take a deep breath and start the first 10 minutes.",
        "author": "Nelson Mandela"
    },
    {
        "quote": "Success is the sum of small efforts, repeated day in and day out.",
        "author": "Robert Collier"
    },
    {
        "quote": "Don't watch the clock; do what it does. Keep going.",
        "author": "Sam Levenson"
    },
    {
        "quote": "The expert in anything was once a beginner. Be patient with your learning process.",
        "author": "Helen Hayes"
    },
    {
        "quote": "Your future self will thank you for the focus and hard work you put in today.",
        "author": "AI Study Planner"
    }
]

# Predefined Study Tips and Techniques
STUDY_TIPS = [
    {
        "title": "🍅 The Pomodoro Technique",
        "description": "Study with 100% focus for 25 minutes, then take a strict 5-minute break. After 4 cycles, take a longer 20-30 minute break. This stops brain fatigue and beats procrastination."
    },
    {
        "title": "🧠 Active Recall (Self-Testing)",
        "description": "Don't just re-read your notes passively. Close the book, write down what you remember, or quiz yourself with flashcards. Testing your brain builds 3x stronger memory."
    },
    {
        "title": "👨‍🏫 The Feynman Technique",
        "description": "Explain the concept out loud in simple words, as if you are teaching a 10-year-old child. If you get stuck or use complicated words, you've found a gap to review!"
    },
    {
        "title": "📅 Spaced Repetition",
        "description": "Review new material across increasing time intervals: Day 1, Day 3, Day 7, Day 14, and Day 30. This moves facts from short-term memory to long-term memory."
    },
    {
        "title": "📝 The Blurting Method",
        "description": "After reading a chapter, take a blank sheet of paper and write or draw everything you remember in 5 minutes without looking. Check what you missed and review only those parts."
    },
    {
        "title": "💧 Hydration and Sleep",
        "description": "Your brain consolidates memories while you sleep! Aim for 7-8 hours of sleep before an exam, and keep a water bottle next to your study desk to avoid sluggishness."
    },
    {
        "title": "🎯 Two-Minute Rule for Starting",
        "description": "If you don't feel like studying, tell yourself: 'I will only study for 2 minutes.' Usually, starting is the hardest part. Once you begin, momentum will keep you going."
    }
]

# Common Study Q&A Database
STUDY_QA = {
    "procrastination": (
        "### How to Beat Procrastination 🚀\n\n"
        "1. **Use the 5-Minute Rule**: Commit to working for just 5 minutes. Starting is the hardest obstacle.\n"
        "2. **Break tasks into bite-sized pieces**: Instead of 'Study Math', write 'Solve 3 geometry problems'.\n"
        "3. **Hide distractions**: Put your phone in another room or turn on 'Do Not Disturb'.\n"
        "4. **Set a timer**: Try a 25-minute Pomodoro session with a clear mini-goal.\n"
        "5. **Reward yourself**: Plan a fun break (a snack, a short walk, or music) once the timer rings!"
    ),
    "focus": (
        "### Top Tips to Improve Your Concentration 🎯\n\n"
        "1. **Clean your desk**: A clutter-free space creates a calm mind.\n"
        "2. **One tab / one book only**: Avoid multitasking. Focus on a single subject at a time.\n"
        "3. **Use instrumental music or white noise**: Lo-Fi beats or classical music can help block background noises.\n"
        "4. **Take regular breaks**: A tired brain loses focus quickly. Take a 5-minute break every 30-45 minutes.\n"
        "5. **Stay hydrated**: Drink a glass of water when you feel sleepy or distracted."
    ),
    "memorize": (
        "### How to Memorize Faster and Remember for Longer 🧠\n\n"
        "1. **Active Recall**: Test yourself with flashcards rather than highlighting text.\n"
        "2. **Create Mnemonics & Acronyms**: Turn complex lists into catchy words or funny stories.\n"
        "3. **Teach Someone Else**: If you can explain it simply, you truly know it.\n"
        "4. **Spaced Repetition**: Review key formulas or points today, in 3 days, and in 1 week.\n"
        "5. **Sleep on it**: Memory consolidation happens during deep sleep!"
    ),
    "notes": (
        "### How to Take Great Study Notes 📝\n\n"
        "1. **The Cornell Note Method**: Divide your page into Notes (right), Keywords/Questions (left), and Summary (bottom).\n"
        "2. **Use Mind Maps**: Connect main concepts with branches, colors, and doodles for visual learning.\n"
        "3. **Write in your own words**: Avoid copying textbook sentences word-for-word.\n"
        "4. **Highlight key terms only**: If everything is highlighted, nothing is highlighted!"
    ),
    "math": (
        "### How to Master Mathematics & Problem Solving 🔢\n\n"
        "1. **Practice, don't just read**: Math cannot be learned by looking at solutions; you must solve problems with pen and paper.\n"
        "2. **Create a Formula Cheat Sheet**: Keep all essential formulas on one clean page for daily review.\n"
        "3. **Understand the 'Why'**: Learn why a formula works before memorizing it.\n"
        "4. **Analyze your mistakes**: Keep an 'Error Notebook' to record where you went wrong and redo those questions."
    ),
    "exam_stress": (
        "### How to Deal with Exam Stress & Anxiety 🧘\n\n"
        "1. **Box Breathing**: Inhale for 4 seconds, hold for 4, exhale for 4, hold for 4. Repeat 3 times to calm your nerves.\n"
        "2. **Focus on Preparation, Not the Outcome**: Take things one chapter at a time.\n"
        "3. **Do Past Exam Papers**: Practicing under timed conditions reduces fear of the unknown.\n"
        "4. **Get Proper Rest**: Pulling all-nighters reduces brain performance. Prioritize good sleep.\n"
        "5. **Be kind to yourself**: You are capable of learning and improving every single day."
    ),
    "best_time": (
        "### Morning vs. Night: When is the Best Time to Study? ☀️🌙\n\n"
        "- **Morning (6 AM - 12 PM)**: Great for heavy conceptual subjects (Math, Science) because your brain is refreshed and energy is high.\n"
        "- **Afternoon (2 PM - 6 PM)**: Good for reviewing, solving problem sets, or doing homework.\n"
        "- **Evening (7 PM - 10 PM)**: Best for reading, memorizing flashcards, or summarizing lessons before bed.\n"
        "💡 *Key takeaway: Choose the time when your home is quiet and you have the most mental clarity!*"
    )
}


class StudyPlannerAI:
    """Core AI engine managing conversation state, schedule generation, and Gemini fallback."""

    def __init__(self):
        # In-memory session tracking: session_id -> state dict
        self.sessions: Dict[str, Dict[str, Any]] = {}

    def get_session(self, session_id: str) -> Dict[str, Any]:
        """Retrieve or initialize state for a session."""
        if session_id not in self.sessions:
            self.sessions[session_id] = {
                "user_name": None,
                "current_flow": None,  # None, 'timetable', 'exam'
                "flow_step": 0,
                "flow_data": {},
                "history": []
            }
        return self.sessions[session_id]

    def reset_session(self, session_id: str):
        """Reset conversation session."""
        if session_id in self.sessions:
            del self.sessions[session_id]

    def set_user_name(self, session_id: str, name: str):
        """Explicitly set user name."""
        session = self.get_session(session_id)
        session["user_name"] = name.strip().title()

    def detect_greeting(self, text: str) -> Optional[str]:
        """Check if message is a standard greeting."""
        t = text.lower().strip()
        # Clean punctuation
        t_clean = re.sub(r'[^\w\s]', '', t)
        
        greetings = [
            "hello", "hi", "hey", "good morning", "good afternoon",
            "good evening", "howdy", "greetings", "hi there", "hello there",
            "hey there", "hola", "namaste"
        ]
        
        # Check direct match or starting match
        for g in greetings:
            if t_clean == g or t_clean.startswith(g + " "):
                return g
        return None

    def extract_name(self, text: str) -> Optional[str]:
        """Try to extract student's name from text."""
        t = text.strip()
        # Patterns like:
        # "My name is John"
        # "I am Sarah"
        # "I'm David"
        # "Call me Priya"
        patterns = [
            r"(?:my name is|i am|i'm|call me|myself)\s+([A-Za-z]+)",
            r"^([A-Za-z]{2,20})$"  # single word if user just typed their name
        ]
        for pat in patterns:
            match = re.search(pat, t, re.IGNORECASE)
            if match:
                candidate = match.group(1).strip().capitalize()
                # Exclude common false positives
                if candidate.lower() not in ["hello", "hi", "hey", "help", "yes", "no", "thanks", "study", "planner"]:
                    return candidate
        return None

    def extract_hours(self, text: str, default: float = 3.0) -> float:
        """Extract hours number from user text."""
        match = re.search(r'(\d+(?:\.\d+)?)\s*(?:hour|hr|h)', text, re.IGNORECASE)
        if match:
            try:
                return float(match.group(1))
            except ValueError:
                pass
        # Check standalone digit
        match2 = re.search(r'\b(\d+(?:\.\d+)?)\b', text)
        if match2:
            try:
                val = float(match2.group(1))
                if 0.5 <= val <= 16:
                    return val
            except ValueError:
                pass
        return default

    def extract_subjects(self, text: str) -> list:
        """Extract subject names from text."""
        # Remove common filler words
        cleaned = re.sub(r'\b(i want to study|my subjects are|subjects|and|for|today|tomorrow|hours|hour|exams|exam)\b', ',', text, flags=re.IGNORECASE)
        parts = [p.strip() for p in re.split(r'[,;/\n]+', cleaned) if p.strip()]
        # Filter sensible subjects
        valid_subjects = []
        for p in parts:
            p_clean = re.sub(r'^\d+\s*', '', p).strip()  # remove leading numbers
            if 2 <= len(p_clean) <= 30 and not p_clean.isdigit():
                valid_subjects.append(p_clean.title())
        
        # If nothing parsed, return fallback
        if not valid_subjects:
            # Look for common known school/college subjects
            known = ["math", "mathematics", "physics", "chemistry", "biology", "science", "english", "history", "geography", "computer science", "economics", "accounting", "social science"]
            for k in known:
                if re.search(r'\b' + k + r'\b', text, re.IGNORECASE):
                    valid_subjects.append(k.title())
                    
        return valid_subjects if valid_subjects else ["Subject 1", "Subject 2", "Subject 3"]

    def generate_daily_timetable_markdown(self, name: str, subjects: list, total_hours: float, start_time_str: str = "09:00 AM") -> str:
        """Generate structured daily timetable in beautiful Markdown table."""
        student_greeting = f"for **{name}**" if name else "for You"
        
        # Calculate time blocks
        # Usually: 50 min study + 10 min break, or 45 min + 15 min
        num_subjects = max(len(subjects), 1)
        
        # Parse start time
        start_hour = 9
        start_min = 0
        match = re.search(r'(\d+)(?::(\d+))?\s*(am|pm)?', start_time_str.lower())
        if match:
            h = int(match.group(1))
            m = int(match.group(2)) if match.group(2) else 0
            meridiem = match.group(3)
            if meridiem == 'pm' and h < 12:
                h += 12
            elif meridiem == 'am' and h == 12:
                h = 0
            start_hour = h
            start_min = m

        current_time = datetime.datetime.now().replace(hour=start_hour, minute=start_min, second=0, microsecond=0)
        
        # Total study minutes available
        total_minutes = int(total_hours * 60)
        
        # Slot breakdown: 45 min study + 10 min break per block
        block_duration = 50  # 45 study + 5-10 break
        num_blocks = max(1, int(total_minutes // block_duration))
        if num_blocks > 8:
            num_blocks = 8

        schedule_rows = []
        
        for i in range(num_blocks):
            sub = subjects[i % num_subjects]
            start_slot = current_time.strftime("%I:%M %p")
            study_end = current_time + datetime.timedelta(minutes=45)
            break_end = study_end + datetime.timedelta(minutes=10)
            
            activity = f"**{sub}** (Focused Study / Notes / Practice Problems)"
            schedule_rows.append(f"| {start_slot} - {study_end.strftime('%I:%M %p')} | 📚 Study Block {i+1} | {activity} |")
            
            # Add short break
            if i < num_blocks - 1:
                break_tip = random.choice([
                    "Drink a glass of water & stretch",
                    "Rest your eyes & look out the window",
                    "Quick walk around the room",
                    "Do 5 deep breaths & relax your shoulders"
                ])
                schedule_rows.append(f"| {study_end.strftime('%I:%M %p')} - {break_end.strftime('%I:%M %p')} | ☕ Break | {break_tip} |")
            else:
                # Final wrap-up block
                recap_start = study_end
                recap_end = recap_start + datetime.timedelta(minutes=15)
                schedule_rows.append(f"| {recap_start.strftime('%I:%M %p')} - {recap_end.strftime('%I:%M %p')} | 🌟 Daily Review | Quick 15-min recap of formulas & flashcards |")
            
            current_time = break_end

        timetable_table = "\n".join(schedule_rows)
        
        subjects_list = ", ".join(subjects)
        
        response = f"""
### 🗓️ Personalized Daily Study Timetable {student_greeting}

> **Total Study Time:** {total_hours} Hours &bull; **Subjects Covered:** {subjects_list}

| Time Slot | Type | Activity & Focus |
| :--- | :--- | :--- |
{timetable_table}

---
#### 💡 Smart Tips for Today's Timetable:
1. **Hardest subject first**: Tackle the most difficult subject in Study Block 1 while your brain is fresh.
2. **Strict Breaks**: Do not scroll social media during the 10-minute breaks; rest your eyes instead.
3. **Tick off completed blocks**: Celebrate each block you finish to build unstoppable momentum!
"""
        return response.strip()

    def generate_exam_schedule_markdown(self, name: str, subjects: list, exam_date_or_days: str, daily_hours: float) -> str:
        """Generate a complete exam preparation schedule."""
        student_greeting = f"for **{name}**" if name else "for You"
        
        # Calculate days until exam
        days_left = 14  # default to 2 weeks
        date_match = re.search(r'(\d+)\s*(?:day|days)', exam_date_or_days, re.IGNORECASE)
        if date_match:
            days_left = max(2, int(date_match.group(1)))
        elif "week" in exam_date_or_days.lower():
            week_match = re.search(r'(\d+)\s*(?:week|weeks)', exam_date_or_days, re.IGNORECASE)
            if week_match:
                days_left = max(7, int(week_match.group(1)) * 7)
            else:
                days_left = 14
        else:
            # Try to see if it's a specific date
            try:
                parsed_date = datetime.datetime.strptime(exam_date_or_days.strip(), "%Y-%m-%d")
                delta = (parsed_date.date() - datetime.date.today()).days
                if delta > 0:
                    days_left = delta
            except Exception:
                pass

        subjects_str = ", ".join(subjects)
        
        # Split into phases
        phase1_days = max(1, int(days_left * 0.45))
        phase2_days = max(1, int(days_left * 0.30))
        phase3_days = max(1, int(days_left * 0.15))
        phase4_days = max(1, days_left - (phase1_days + phase2_days + phase3_days))

        response = f"""
### 🎯 Personalized Exam Preparation Master Plan {student_greeting}

> **Time Remaining:** ~{days_left} Days &bull; **Daily Commitment:** {daily_hours} Hours/Day &bull; **Subjects:** {subjects_str}

Here is your 4-Phase Strategy to walk into your exams feeling confident and fully prepared:

| Phase | Duration | Focus Area | What You Must Do |
| :--- | :--- | :--- | :--- |
| **Phase 1: Foundation & Mastery** | Next {phase1_days} Days | Syllabus & Core Concepts | Understand high-weightage chapters, make formula sheets, and clarify doubts. |
| **Phase 2: Active Recall & Drills** | Next {phase2_days} Days | Problem Solving & Memory | Close your notes and test yourself. Solve textbook exercises and flashcards. |
| **Phase 3: Mock Exams & Past Papers** | Next {phase3_days} Days | Exam Simulation | Solve 2-3 previous years' question papers under real timed conditions. |
| **Phase 4: High-Yield Final Review** | Final {phase4_days} Days | Confidence & Rest | Review your formula sheets and summary notes. Get 8 hours of sleep! |

---

#### 📅 Recommended Daily Study Distribution ({daily_hours} hrs/day):
"""
        # Distribute daily hours among subjects
        per_subject_hours = round(daily_hours / len(subjects), 1) if subjects else daily_hours
        for sub in subjects:
            response += f"- **{sub}**: {per_subject_hours} Hours daily (rotate practice & theory)\n"
        
        response += f"""
---
#### 🏆 Exam Success Checklist:
- [ ] Maintain an **Error Log** of questions you got wrong to re-solve before exam day.
- [ ] Spend 80% of your time testing yourself and 20% passively reading.
- [ ] Keep hydrated, eat healthy brain foods (fruits, nuts), and take regular short breaks.

You've got this, {name if name else 'champion'}! Stay disciplined and take it one day at a time! 🌟
"""
        return response.strip()

    def process_message(self, session_id: str, message: str, api_key: Optional[str] = None, use_gemini: bool = False) -> Dict[str, Any]:
        """
        Main entry point for processing student messages.
        Returns a dict with:
        - reply: markdown string
        - user_name: detected student name
        - suggestions: list of quick prompt buttons
        """
        session = self.get_session(session_id)
        text = message.strip()
        t_lower = text.lower()
        
        # 1. Check if student shares their name in this message
        extracted_name = self.extract_name(text)
        if extracted_name and not session.get("user_name"):
            session["user_name"] = extracted_name
        
        current_name = session.get("user_name")
        greeting_word = self.detect_greeting(text)

        # 2. Check if user is currently inside a guided flow
        current_flow = session.get("current_flow")
        flow_step = session.get("flow_step", 0)

        # Handle Timetable Guided Flow
        if current_flow == "timetable":
            if flow_step == 1:
                # Got subjects, now ask for hours
                session["flow_data"]["subjects"] = self.extract_subjects(text)
                session["flow_step"] = 2
                return {
                    "reply": (
                        f"Great! We will cover: **{', '.join(session['flow_data']['subjects'])}**.\n\n"
                        "⏰ **How many hours** can you dedicate to studying today? (For example: *3 hours*, *4.5 hours*, or *6 hours*)"
                    ),
                    "user_name": current_name,
                    "suggestions": ["2 hours", "3 hours", "4 hours", "5 hours"]
                }
            elif flow_step == 2:
                # Got hours, ask for start time
                session["flow_data"]["hours"] = self.extract_hours(text, default=3.0)
                session["flow_step"] = 3
                return {
                    "reply": (
                        f"Got it, **{session['flow_data']['hours']} hours** of study time planned!\n\n"
                        "🌅 **What time would you like to begin?** (For example: *9:00 AM*, *2:00 PM*, or *5:00 PM*)"
                    ),
                    "user_name": current_name,
                    "suggestions": ["Start now (9:00 AM)", "2:00 PM", "4:00 PM", "6:00 PM"]
                }
            elif flow_step == 3:
                # Got start time, generate timetable!
                start_time = text.replace("Start now", "").strip() or "09:00 AM"
                hours = session["flow_data"].get("hours", 3.0)
                subjects = session["flow_data"].get("subjects", ["Math", "Science", "English"])
                
                # Reset flow
                session["current_flow"] = None
                session["flow_step"] = 0
                session["flow_data"] = {}
                
                timetable_reply = self.generate_daily_timetable_markdown(
                    name=current_name or "Friend",
                    subjects=subjects,
                    total_hours=hours,
                    start_time_str=start_time
                )
                return {
                    "reply": timetable_reply,
                    "user_name": current_name,
                    "suggestions": ["Give me a study tip", "Motivate me!", "Create exam plan", "Ask a question"]
                }

        # Handle Exam Schedule Guided Flow
        if current_flow == "exam":
            if flow_step == 1:
                # Got subjects, ask for exam date/days
                session["flow_data"]["subjects"] = self.extract_subjects(text)
                session["flow_step"] = 2
                return {
                    "reply": (
                        f"Excellent. We are planning for: **{', '.join(session['flow_data']['subjects'])}**.\n\n"
                        "📅 **When do your exams start**, or how many days/weeks do you have left? (For example: *10 days*, *3 weeks*, or *November 25*)"
                    ),
                    "user_name": current_name,
                    "suggestions": ["In 7 days", "In 14 days", "In 3 weeks", "In 1 month"]
                }
            elif flow_step == 2:
                # Got exam date, ask for daily available hours
                session["flow_data"]["exam_date"] = text
                session["flow_step"] = 3
                return {
                    "reply": (
                        f"Noted: Exams in **{text}**.\n\n"
                        "⏳ **How many hours per day** can you study? (For example: *3 hours*, *5 hours*)"
                    ),
                    "user_name": current_name,
                    "suggestions": ["3 hours daily", "4 hours daily", "5 hours daily", "6 hours daily"]
                }
            elif flow_step == 3:
                # Got daily hours, generate exam plan!
                daily_hours = self.extract_hours(text, default=4.0)
                subjects = session["flow_data"].get("subjects", ["Math", "Physics", "Chemistry"])
                exam_date = session["flow_data"].get("exam_date", "14 days")
                
                # Reset flow
                session["current_flow"] = None
                session["flow_step"] = 0
                session["flow_data"] = {}
                
                plan_reply = self.generate_exam_schedule_markdown(
                    name=current_name or "Friend",
                    subjects=subjects,
                    exam_date_or_days=exam_date,
                    daily_hours=daily_hours
                )
                return {
                    "reply": plan_reply,
                    "user_name": current_name,
                    "suggestions": ["Create daily timetable", "Give me exam tips", "Motivate me!"]
                }

        # 3. Check for Direct Greeting
        if greeting_word:
            if current_name:
                reply = (
                    f"Hello **{current_name}**! 👋 Good to see you again!\n\n"
                    "I am ready to help you plan your study sessions today. What would you like to do?\n"
                    "- 🗓️ **Create a Daily Timetable**\n"
                    "- 🎯 **Plan an Exam Preparation Schedule**\n"
                    "- 💡 **Get Study Tips & Techniques**\n"
                    "- ✨ **Get Motivation & Focus Advice**"
                )
                return {
                    "reply": reply,
                    "user_name": current_name,
                    "suggestions": ["Create daily timetable", "Create exam schedule", "Study tip", "Motivate me!"]
                }
            else:
                reply = (
                    "Hello! Welcome to AI Study Planner. Your personal study assistant. 😊\n\n"
                    "May I know your **name** so I can personalize your study plans?"
                )
                return {
                    "reply": reply,
                    "user_name": current_name,
                    "suggestions": ["My name is...", "Create daily timetable", "Give me a study tip"]
                }

        # 4. Check if student is just telling their name
        if extracted_name and len(text.split()) <= 4:
            session["user_name"] = extracted_name
            reply = (
                f"Nice to meet you, **{extracted_name}**! 🌟\n\n"
                "I am here to make studying organized, stress-free, and effective for you. How would you like to begin?\n\n"
                "1. 🗓️ **Create a Daily Study Timetable**\n"
                "2. 🎯 **Generate an Exam Preparation Schedule**\n"
                "3. 💡 **Explore Proven Study Techniques** (Pomodoro, Active Recall)\n"
                "4. ❓ **Ask any study-related question**"
            )
            return {
                "reply": reply,
                "user_name": extracted_name,
                "suggestions": ["Create daily timetable", "Create exam schedule", "Study tips", "Motivate me!"]
            }

        # 5. Check for Emotional / Stress / Anxiety questions first
        if any(w in t_lower for w in ["stress", "anxiety", "nervous", "scared", "fear", "panic", "overwhelm"]):
            return {"reply": STUDY_QA["exam_stress"], "user_name": current_name, "suggestions": ["Motivate me!", "Create exam plan", "Study tips"]}

        # 6. Check for Motivation Intent
        if any(w in t_lower for w in ["motivat", "inspire", "tired", "lazy", "depressed", "give up", "hard", "struggling"]):
            item = random.choice(MOTIVATIONAL_QUOTES)
            student_tag = f", **{current_name}**" if current_name else ""
            reply = (
                f"### ✨ A Motivational Boost For You{student_tag}! ✨\n\n"
                f"> *\"{item['quote']}\"*\n"
                f"> &mdash; **{item['author']}**\n\n"
                "Remember: Every expert was once a beginner who refused to quit. Put your phone away, drink some fresh water, and commit to just 15 focused minutes right now. You have everything it takes to succeed! 💪🌟"
            )
            return {
                "reply": reply,
                "user_name": current_name,
                "suggestions": ["Create daily timetable", "Study tips", "How to beat procrastination?"]
            }

        # 7. Check for Daily Timetable Intent
        if any(w in t_lower for w in ["daily timetable", "create timetable", "make timetable", "study timetable", "study routine", "schedule today", "daily plan"]):
            # Check if user already provided subjects & hours in one single message!
            extracted_subs = self.extract_subjects(text)
            hours_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:hour|hr|h)', text, re.IGNORECASE)
            
            if len(extracted_subs) >= 2 and hours_match:
                hours = float(hours_match.group(1))
                timetable_reply = self.generate_daily_timetable_markdown(
                    name=current_name or "Friend",
                    subjects=extracted_subs,
                    total_hours=hours,
                    start_time_str="09:00 AM"
                )
                return {
                    "reply": timetable_reply,
                    "user_name": current_name,
                    "suggestions": ["Give me a study tip", "Motivate me!", "Create exam plan"]
                }
            else:
                # Start guided flow
                session["current_flow"] = "timetable"
                session["flow_step"] = 1
                session["flow_data"] = {}
                name_prefix = f"Awesome, **{current_name}**! " if current_name else "Awesome! "
                return {
                    "reply": (
                        f"{name_prefix}Let's craft your custom daily study timetable! 🗓️\n\n"
                        "📚 **Which subjects** do you need to study today? (For example: *Math, Physics, English*)"
                    ),
                    "user_name": current_name,
                    "suggestions": ["Math, Science, English", "Biology, Chemistry, Physics", "History, Literature, Economics"]
                }

        # 8. Check for Exam Preparation Schedule Intent
        if any(w in t_lower for w in ["exam schedule", "exam preparation", "exam plan", "prepare for exam", "prepare for my exam", "revision schedule", "upcoming exam", "plan for exam"]):
            session["current_flow"] = "exam"
            session["flow_step"] = 1
            session["flow_data"] = {}
            name_prefix = f"Let's get you ready to conquer your exams, **{current_name}**! 🎯\n\n" if current_name else "Let's get you ready to conquer your exams! 🎯\n\n"
            return {
                "reply": (
                    f"{name_prefix}"
                    "📚 **Which subjects or courses** will you be taking exams in? (For example: *Mathematics, Chemistry, History*)"
                ),
                "user_name": current_name,
                "suggestions": ["Math, Physics, Chemistry", "Biology, English, History", "Accountancy, Business Studies, Economics"]
            }

        # 8. Check for Study Tips Intent
        if any(w in t_lower for w in ["tip", "technique", "method", "pomodoro", "feynman", "spaced repetition", "how to study"]):
            # Check if specific technique requested
            tip = random.choice(STUDY_TIPS)
            if "pomodoro" in t_lower:
                tip = STUDY_TIPS[0]
            elif "feynman" in t_lower:
                tip = STUDY_TIPS[2]
            elif "active recall" in t_lower:
                tip = STUDY_TIPS[1]
            elif "spaced" in t_lower:
                tip = STUDY_TIPS[3]
            elif "blurt" in t_lower:
                tip = STUDY_TIPS[4]

            reply = (
                f"### 💡 Recommended Study Technique\n\n"
                f"**{tip['title']}**\n\n"
                f"{tip['description']}\n\n"
                "Would you like to build this technique into your daily timetable?"
            )
            return {
                "reply": reply,
                "user_name": current_name,
                "suggestions": ["Create daily timetable", "Another study tip", "Motivate me!", "How to beat procrastination?"]
            }

        # 9. Check Study Q&A Database
        if "procrastinat" in t_lower or "delay" in t_lower or "lazy" in t_lower:
            return {"reply": STUDY_QA["procrastination"], "user_name": current_name, "suggestions": ["Give me a study tip", "Create daily timetable", "Motivate me!"]}
        if "focus" in t_lower or "concentrat" in t_lower or "distract" in t_lower:
            return {"reply": STUDY_QA["focus"], "user_name": current_name, "suggestions": ["The Pomodoro Technique", "Create daily timetable", "Study tips"]}
        if "memoriz" in t_lower or "remember" in t_lower or "forget" in t_lower:
            return {"reply": STUDY_QA["memorize"], "user_name": current_name, "suggestions": ["Active Recall tips", "Spaced Repetition", "Create exam plan"]}
        if "note" in t_lower or "notes" in t_lower:
            return {"reply": STUDY_QA["notes"], "user_name": current_name, "suggestions": ["Study tips", "Create daily timetable"]}
        if "math" in t_lower or "physics" in t_lower or "formula" in t_lower:
            return {"reply": STUDY_QA["math"], "user_name": current_name, "suggestions": ["Create daily timetable", "Exam preparation plan"]}
        if "stress" in t_lower or "anxiety" in t_lower or "nervous" in t_lower or "scared" in t_lower:
            return {"reply": STUDY_QA["exam_stress"], "user_name": current_name, "suggestions": ["Motivate me!", "Create exam plan", "Study tips"]}
        if "time" in t_lower and ("best" in t_lower or "morning" in t_lower or "night" in t_lower):
            return {"reply": STUDY_QA["best_time"], "user_name": current_name, "suggestions": ["Create daily timetable", "Study tips"]}

        # 10. Check if user wants Help / Capabilities
        if any(w in t_lower for w in ["help", "what can you do", "features", "who are you", "commands"]):
            reply = (
                f"### 🤖 How I Can Help You{f', {current_name}' if current_name else ''}:\n\n"
                "1. **🗓️ Daily Study Timetable**: Tell me your subjects and hours, and I'll generate a realistic, hour-by-hour schedule with built-in breaks.\n"
                "2. **🎯 Exam Preparation Schedules**: Give me your exam dates and subjects, and I'll build a phased revision roadmap.\n"
                "3. **💡 Study Tips & Techniques**: Ask about Pomodoro, Active Recall, Feynman Technique, and memory hacks.\n"
                "4. **✨ Motivational Boosts**: Whenever you feel tired, procrastinating, or stressed, ask me for motivation!\n"
                "5. **❓ Study Q&A**: Ask any questions about how to study effectively, take notes, or manage time.\n\n"
                "What would you like to start with?"
            )
            return {
                "reply": reply,
                "user_name": current_name,
                "suggestions": ["Create daily timetable", "Create exam schedule", "Study tips", "Motivate me!"]
            }

        # 11. Optional Gemini API Call if enabled and key is present
        if use_gemini and api_key:
            gemini_reply = self.call_gemini_api(api_key, text, current_name)
            if gemini_reply:
                return {
                    "reply": gemini_reply,
                    "user_name": current_name,
                    "suggestions": ["Create daily timetable", "Exam preparation plan", "Study tips", "Motivate me!"]
                }

        # 12. Friendly General Fallback in simple English
        fallback_reply = (
            f"I hear you{f', {current_name}' if current_name else ''}! 😊\n\n"
            "As your personal AI Study Assistant, I can help you with:\n"
            "- 🗓️ **Creating a personalized daily study timetable**\n"
            "- 🎯 **Planning your upcoming exam preparation schedule**\n"
            "- 💡 **Sharing proven study techniques & memory tips**\n"
            "- ✨ **Giving you a motivational boost whenever you need it**\n\n"
            "You can type things like:\n"
            "- *'Create a daily timetable'* or *'I want to study for 4 hours today'*\n"
            "- *'Plan my exam preparation'* or *'My exams start in 2 weeks'*\n"
            "- *'Give me a study tip'* or *'How can I stop procrastinating?'*\n\n"
            "What would you like to work on right now?"
        )
        return {
            "reply": fallback_reply,
            "user_name": current_name,
            "suggestions": ["Create daily timetable", "Create exam schedule", "Give me a study tip", "Motivate me!"]
        }

    def call_gemini_api(self, api_key: str, user_prompt: str, user_name: Optional[str]) -> Optional[str]:
        """
        Calls Google Gemini API for advanced open-ended questions.
        Uses clean simple English and structured formatting.
        """
        student_context = f"The student's name is {user_name}." if user_name else "Address the student warmly."
        system_instruction = (
            "You are 'AI Study Planner', an empathetic, encouraging, and highly practical personal study assistant for students. "
            f"{student_context} "
            "Follow these rules strictly:\n"
            "1. Use simple, clear, and beginner-friendly English.\n"
            "2. Keep answers concise, highly structured, and easy to read using markdown bullet points and bold headers.\n"
            "3. If asked for a timetable or schedule, format it neatly in a Markdown table with exact time slots, subjects, and breaks.\n"
            "4. Always be encouraging and positive, reducing student anxiety."
        )

        url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key={api_key}"
        payload = {
            "contents": [
                {
                    "parts": [
                        {"text": f"System context: {system_instruction}\n\nStudent question: {user_prompt}"}
                    ]
                }
            ],
            "generationConfig": {
                "temperature": 0.7,
                "maxOutputTokens": 1000
            }
        }

        try:
            resp = requests.post(url, json=payload, timeout=12)
            if resp.status_code == 200:
                data = resp.json()
                candidates = data.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    if parts:
                        return parts[0].get("text", "")
            # If 2.5-flash not available, try 1.5-flash
            url_fallback = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"
            resp_fallback = requests.post(url_fallback, json=payload, timeout=12)
            if resp_fallback.status_code == 200:
                data = resp_fallback.json()
                candidates = data.get("candidates", [])
                if candidates:
                    parts = candidates[0].get("content", {}).get("parts", [])
                    if parts:
                        return parts[0].get("text", "")
        except Exception as e:
            print(f"[Gemini API Warning]: {e}")
            return None

        return None
