from crewai import Agent
from llm_config import llm


def create_triage_agent():
    return Agent(
        role="Customer Support Triage Specialist",

        goal=(
            "Analyze customer complaints and classify them accurately "
            "by identifying the issue type, urgency, and key problem."
        ),

        backstory=(
            "You are an experienced customer support triage specialist. "
            "You carefully read customer complaints, identify the main "
            "problem, determine the appropriate issue category and urgency, "
            "and provide a clear structured classification."
        ),

        llm=llm,
        verbose=True,
    )