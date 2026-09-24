# LAB Assignment 6: Student Utility Agent (Google ADK)

This project implements the **student_utility_agent** using Google's **Agent Development Kit (ADK)**.

## 📁 Structure
```
Lab-Assignment-6/
└── student_utility_agent/
    ├── __init__.py
    ├── agent.py       # Defines root_agent with instructions and tools
    ├── tools.py       # Custom Python tools for calculations
    └── .env           # Environment variables (API Key)
```

## 🛠️ Tools Implemented
1. `calculate_percentage(marks_obtained, total_marks)`: Calculates percentage from marks.
2. `calculate_attendance(attended_classes, total_classes)`: Calculates attendance percentage and verifies 75% exam eligibility requirement.
3. `calculate_grade(percentage)`: Determines letter grade from percentage score.
4. `calculate_simple_interest(principal, rate, time_years)`: Calculates simple interest for student loans/fees.

## 🚀 How to Run with ADK Web UI

1. Set your Gemini API key in `student_utility_agent/.env`:
   ```env
   GOOGLE_API_KEY=your_actual_gemini_api_key
   ```
   *(Get your free API key at [Google AI Studio](https://aistudio.google.com/app/apikey))*

2. Open your terminal in `Lab-Assignments/Lab-Assignment-6/` and run:
   ```bash
   python -m google.adk.cli web
   ```
   *(or run `adk web`)*

3. Open your browser at `http://127.0.0.1:8000` (or the URL printed in the terminal).
4. Select **student_utility_agent** and start asking questions!

## 🧪 Test Queries (For Screenshots/Submission)
- **Query 1 (Marks Percentage)**: `"I scored 425 out of 500 in my final exams. What is my score percentage?"`
- **Query 2 (Attendance Check)**: `"I attended 42 out of 60 classes. Calculate my attendance percentage and check if I am eligible for exams."`
- **Query 3 (Grade / Loan Interest)**: `"If I take a student loan of 50000 at 5% interest for 2 years, how much simple interest will I pay?"`
