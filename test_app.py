"""
Test Suite for AI STUDY PLANNER
Validates all 12 core requirements automatically.
"""

import unittest
from ai_engine import StudyPlannerAI
from app import app


class TestStudyPlannerAI(unittest.TestCase):
    def setUp(self):
        self.ai = StudyPlannerAI()
        self.session_id = "test_session_1"

    def test_greeting_support(self):
        """Test Requirement 3: Support greetings (Hello, Hi, Hey, Good morning)."""
        greetings = ["Hello", "Hi", "Hey", "Good morning", "good evening", "hi there"]
        for g in greetings:
            res = self.ai.process_message(self.session_id, g)
            self.assertTrue(
                "Welcome to AI Study Planner" in res["reply"] or "Hello" in res["reply"],
                f"Failed greeting check for: {g}"
            )

    def test_ask_and_remember_name(self):
        """Test Requirement 4: Ask student for their name and remember it."""
        # Step 1: User says hello, bot asks for name
        res1 = self.ai.process_message(self.session_id, "Hello")
        self.assertIn("name", res1["reply"].lower())

        # Step 2: User provides name
        res2 = self.ai.process_message(self.session_id, "My name is Alex")
        self.assertEqual(res2["user_name"], "Alex")
        self.assertIn("Alex", res2["reply"])

        # Step 3: Next message still remembers name
        res3 = self.ai.process_message(self.session_id, "Motivate me")
        self.assertIn("Alex", res3["reply"])

    def test_daily_timetable_generation(self):
        """Test Requirement 5: Help students create daily study timetables."""
        res = self.ai.process_message(
            self.session_id,
            "Create a daily timetable for Math, Physics, English for 3 hours starting at 9 AM"
        )
        self.assertIn("Personalized Daily Study Timetable", res["reply"])
        self.assertIn("Study Block", res["reply"])
        self.assertIn("Break", res["reply"])
        self.assertIn("Math", res["reply"])

    def test_guided_timetable_flow(self):
        """Test Requirement 6: Step-by-step questions for subjects, study hours."""
        sid = "flow_session_timetable"
        
        # Step 1: Trigger timetable flow
        r1 = self.ai.process_message(sid, "I want to create a daily timetable")
        self.assertIn("Which subjects", r1["reply"])

        # Step 2: Give subjects
        r2 = self.ai.process_message(sid, "Biology, Chemistry, Physics")
        self.assertIn("How many hours", r2["reply"])

        # Step 3: Give hours
        r3 = self.ai.process_message(sid, "4 hours")
        self.assertIn("What time would you like to begin", r3["reply"])

        # Step 4: Give start time -> Generates full timetable table
        r4 = self.ai.process_message(sid, "9:00 AM")
        self.assertIn("Personalized Daily Study Timetable", r4["reply"])
        self.assertIn("Biology", r4["reply"])

    def test_exam_preparation_schedule(self):
        """Test Requirement 7: Generate personalized exam preparation schedules."""
        sid = "flow_session_exam"
        
        # Step 1: Trigger exam flow
        r1 = self.ai.process_message(sid, "Help me plan my exam preparation")
        self.assertIn("Which subjects", r1["reply"])

        # Step 2: Give subjects
        r2 = self.ai.process_message(sid, "Mathematics, Science, History")
        self.assertIn("When do your exams start", r2["reply"])

        # Step 3: Give exam date/days
        r3 = self.ai.process_message(sid, "in 14 days")
        self.assertIn("How many hours per day", r3["reply"])

        # Step 4: Give daily study hours -> Generates exam plan with 4 phases
        r4 = self.ai.process_message(sid, "5 hours")
        self.assertIn("Personalized Exam Preparation Master Plan", r4["reply"])
        self.assertIn("Phase 1", r4["reply"])
        self.assertIn("Phase 2", r4["reply"])
        self.assertIn("Phase 3", r4["reply"])
        self.assertIn("Phase 4", r4["reply"])

    def test_study_tips_and_motivational_messages(self):
        """Test Requirement 8: Provide study tips and motivational messages."""
        # Motivation
        res_m = self.ai.process_message(self.session_id, "I feel lazy and tired, motivate me")
        self.assertIn("Motivational Boost", res_m["reply"])

        # Study Tips
        res_t = self.ai.process_message(self.session_id, "Can you give me a study tip?")
        self.assertIn("Recommended Study Technique", res_t["reply"])

        # Specific Technique: Pomodoro
        res_p = self.ai.process_message(self.session_id, "Tell me about the pomodoro technique")
        self.assertIn("Pomodoro", res_p["reply"])

    def test_answer_study_questions(self):
        """Test Requirement 9: Answer study-related questions."""
        # Procrastination
        res_proc = self.ai.process_message(self.session_id, "How can I stop procrastinating?")
        self.assertIn("How to Beat Procrastination", res_proc["reply"])

        # Focus / Concentration
        res_foc = self.ai.process_message(self.session_id, "How do I improve concentration?")
        self.assertIn("Improve Your Concentration", res_foc["reply"])

        # Exam Stress
        res_stress = self.ai.process_message(self.session_id, "I feel stressed about my exams")
        self.assertIn("Exam Stress & Anxiety", res_stress["reply"])

        # Mathematics
        res_math = self.ai.process_message(self.session_id, "How do I study math effectively?")
        self.assertIn("Master Mathematics", res_math["reply"])


class TestFlaskAPI(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_home_page_loads(self):
        """Test web UI HTML response."""
        res = self.client.get("/")
        self.assertEqual(res.status_code, 200)
        self.assertIn(b"AI STUDY PLANNER", res.data)
        self.assertIn(b"Personal Study Assistant", res.data)

    def test_api_status(self):
        """Test /api/status endpoint."""
        res = self.client.get("/api/status")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["status"], "online")

    def test_api_chat(self):
        """Test /api/chat endpoint."""
        payload = {"message": "Hello", "session_id": "test_api_sess_1"}
        res = self.client.post("/api/chat", json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertIn("reply", data)
        self.assertIn("suggestions", data)

    def test_api_set_name(self):
        """Test /api/set_name endpoint."""
        payload = {"name": "Priya", "session_id": "test_api_sess_2"}
        res = self.client.post("/api/set_name", json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["user_name"], "Priya")


if __name__ == "__main__":
    unittest.main()
