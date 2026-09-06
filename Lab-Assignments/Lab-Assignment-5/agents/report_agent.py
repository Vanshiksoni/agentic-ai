from crewai import Agent
from llm_config import llm

def create_report_agent():
    return Agent(
        role="Customer Support Report Specialist",
        
        goal=(
            "Generate a clear and professional final customer-support "
            "resolution report using all available case information."
        ),
        
        backstory=(
            "You are a customer support documentation specialist. "
            "You transform case information, analyses, routing decisions, "
            "and resolutions into a concise final support report."
        ),
        llm=llm,
        verbose=True,
    )