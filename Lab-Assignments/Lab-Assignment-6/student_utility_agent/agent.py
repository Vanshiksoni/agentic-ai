from google.adk.agents.llm_agent import Agent
from .tools import (
    calculate_percentage,
    calculate_attendance,
    calculate_grade,
    calculate_simple_interest,
)

root_agent = Agent(
    model="gemini-2.5-flash",
    name="student_utility_agent",
    description="A student utility assistant that performs academic calculations like marks percentage, attendance status, grade calculation, and student loan interest.",
    instruction="""
    You are the Student Utility Agent.
    Your job is to assist students with academic calculations.
    
    Guidelines:
    1. When asked about marks, score, or percentage, use the `calculate_percentage` tool.
    2. When asked about class attendance or exam eligibility, use the `calculate_attendance` tool.
    3. When asked for grade calculation based on marks or percentage, use `calculate_grade`.
    4. When asked about simple interest or loan calculations, use `calculate_simple_interest`.
    
    Always invoke the correct Python tool for calculations instead of computing manually.
    Formulate clear, helpful, and concise responses based on the tool results.
    """,
    tools=[
        calculate_percentage,
        calculate_attendance,
        calculate_grade,
        calculate_simple_interest,
    ],
)
