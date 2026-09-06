from crewai import Agent
from llm_config import llm

def create_resolution_agent():
    return Agent(
        role="Customer Support Resolution Specialist",
        
        goal=(
            "Combine billing and technical analyses with the selected "
            "route and recommend the most appropriate customer resolution."
        ),
        
        backstory=(
            "You are a senior customer support resolution specialist. "
            "You review specialist analyses, customer information, "
            "severity, and routing decisions before recommending a practical "
            "and customer-focused resolution."
        ),
        llm=llm,
        verbose=True,
    )