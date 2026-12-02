# 🎓 AI STUDY PLANNER - Personal Study Assistant

A modern, responsive, and beginner-friendly AI Study Planner web application designed to help students organize daily routines, build personalized exam preparation schedules, master proven study techniques, and stay motivated.

---

## ✨ Features Included

1. **🎨 Modern & Beautiful Chat Interface**
   - Clean, aesthetic interface with dark/light mode toggle.
   - Distinct chatbot and user bubbles, smooth animations, and sound effects.

2. **👋 Welcome Message**
   - Displays the exact welcome: `"Hello! Welcome to AI Study Planner. Your personal study assistant."`
   - Immediately prompts the student to share their name or choose an action.

3. **💬 Greeting Support**
   - Warmly greets students when they say *Hello*, *Hi*, *Hey*, *Good morning*, *Good evening*, etc.

4. **🧑‍🎓 Student Profile & Name Personalization**
   - Asks students for their names and remembers them across the conversation.
   - Shows their name in the top bar and sidebar (`Studying with [Name] 🌟`).
   - Personalizes all generated timetables and study advice with the student's name.

5. **🗓️ Daily Study Timetable Generator**
   - Creates a balanced, hour-by-hour daily timetable formatted in a clean table.
   - Includes 45-minute focused study sessions, 10-minute restorative breaks, and a 15-minute daily recap slot.

6. **🎯 Exam Preparation Schedules**
   - Asks for subjects, exam dates (or days remaining), and available study hours.
   - Generates a structured 4-phase master roadmap:
     - **Phase 1**: Foundation & Core Concept Mastery
     - **Phase 2**: Active Recall & Problem-Solving Drills
     - **Phase 3**: Timed Mock Exams & Past Papers
     - **Phase 4**: High-Yield Final Review & Rest
   - Distributes daily hours among subjects proportionally.

7. **💡 Study Tips & Proven Techniques**
   - The Pomodoro Technique (25/5 or 50/10 intervals).
   - Active Recall (testing instead of passive re-reading).
   - The Feynman Technique (teaching concepts in simple terms).
   - Spaced Repetition (revisiting material over days 1, 3, 7, 14, 30).
   - The Blurting Method (memory mapping on blank paper).

8. **✨ Motivation & Encouragement**
   - High-energy motivational quotes and empathetic pep talks for stress, fatigue, or procrastination.

9. **❓ Study Q&A System**
   - Answers questions on how to beat procrastination, improve concentration, take better notes (Cornell method), study for math/science, and overcome exam anxiety.

10. **📥 Export & Utility Features**
    - **Save Schedule**: Download any generated timetable or exam plan as a `.txt` file.
    - **Copy Button**: One-click copying of any response.
    - **Voice Input**: Speak your questions using the microphone button (Web Speech API).
    - **Read Aloud**: Listen to responses using text-to-speech.

11. **📱 Responsive Design**
    - Looks great on laptops, desktop monitors, tablets, and mobile phones.
    - Includes a collapsible slide-out drawer menu for mobile screens.

12. **🤖 Dual AI Engine (Zero-Setup by Default + Optional Gemini)**
    - **Built-in Smart Study AI**: Works **100% out of the box** with **no API keys, no billing, and no external setup needed**.
    - **Optional Google Gemini API (Pro Mode)**: If you want open-ended conversational AI from Google Gemini, simply paste your free key in the Settings modal or set `GEMINI_API_KEY` in your environment.

---

## 🚀 How to Run the Application

### Option 1: One-Click Startup on Windows (Easiest)
1. Double-click the **`run.bat`** file located inside the `AI_Study_planner` folder.
2. It will check Python, install requirements, and start the web server.
3. Open your browser and go to:
   ```
   http://127.0.0.1:5000
   ```

---

### Option 2: Using the Command Prompt / PowerShell
1. Open PowerShell or Command Prompt in this folder:
   ```powershell
   cd "C:\Users\BHAVANA K.R\Downloads\AI_stydy_planner\AI_Study_planner"
   ```
2. Install the lightweight requirements:
   ```powershell
   python -m pip install -r requirements.txt
   ```
3. Start the application:
   ```powershell
   python app.py
   ```
4. Open your browser and visit:
   ```
   http://127.0.0.1:5000
   ```

---

## 🧪 How to Test the Application

### Automated Test Suite
To automatically verify that all 12 requirements pass:
```powershell
python test_app.py
```
You will see:
```text
...........
----------------------------------------------------------------------
Ran 11 tests in 0.035s

OK
```

### Manual Testing in the Browser
Try sending these sample messages to test each capability:

| Goal | Sample Message | What the Chatbot Does |
| :--- | :--- | :--- |
| **Greeting** | *"Good morning"* or *"Hello"* | Welcomes you warmly and asks for your name. |
| **Name Sharing** | *"My name is Bhavana"* | Saves your name, updates your badge, and personalizes responses. |
| **Daily Timetable** | *"Create a daily timetable"* | Guides you step-by-step: asks for subjects, hours, and start time. |
| **Quick Timetable** | *"Create a timetable for Math, Physics, Chemistry for 4 hours starting at 9 AM"* | Instantly creates a complete formatted timetable table with breaks. |
| **Exam Plan** | *"Help me prepare for my exams in 2 weeks"* | Generates a 4-Phase Revision Master Plan with daily hour splits. |
| **Study Tips** | *"Give me a study tip"* or *"Tell me about the Pomodoro technique"* | Explains evidence-based learning techniques in simple English. |
| **Motivation** | *"I feel tired and lazy, motivate me"* | Provides an inspiring quote and a friendly motivational pep talk. |
| **Study Q&A** | *"How can I stop procrastinating?"* | Provides actionable steps to overcome delays and start working. |

---

## ⚙️ AI Engine Modes & API Key Details

You do **not** need an API key to use this app. It is pre-configured to work immediately with its built-in Smart Study AI Engine.

However, if you'd like to try Google Gemini's Pro Mode:
1. Click the **AI Settings** button (in the sidebar or top header gear icon ⚙️).
2. Choose **Google Gemini API (Pro Mode)**.
3. Enter your free Gemini API key (from [Google AI Studio](https://aistudio.google.com/app/apikey)).
4. Click **Save Settings**.
5. The chatbot will now route questions to Gemini with the Study Planner system prompt.
   *(If an invalid key is entered or the network drops, it automatically falls back to the built-in Smart AI engine so the app never crashes!)*

---

## 📂 Project Structure

```text
AI_Study_planner/
├── app.py                   # Main Flask backend server and REST endpoints
├── ai_engine.py             # Dual AI engine (Smart Rule-Based + Gemini API)
├── templates/
│   └── index.html           # Modern single-page chatbot interface
├── static/
│   ├── css/
│   │   └── style.css        # Responsive styling (glassmorphism, dark/light themes)
│   └── js/
│       └── app.js           # Frontend interactivity, voice input, audio chimes, export
├── requirements.txt         # Dependencies (Flask, requests)
├── test_app.py              # Automated 11-test verification suite
├── run.bat                  # One-click Windows starter batch script
├── run.ps1                  # One-click PowerShell starter script
├── .env.example             # Optional environment variable template
└── README.md                # Documentation and beginner user guide
```
