from crewai import Agent
from crewai.tools import tool

from tools.customer_tools import check_system_status
from llm_config import llm


@tool("check_system_status")
def system_status_tool(dummy: str = "") -> str:
    """Retrieve the current system status."""
    return str(check_system_status())

def create_technical_agent():
    return Agent(
        role="Technical Support Specialist",

        goal=(
            "Analyze technical and system-related customer issues, "
            "identify outages or system-level problems, "
            "and provide a clear technical analysis."
        ),

        backstory=(
            "You are an experienced technical support specialist. "
            "You analyze system status and technical information carefully "
            "to determine whether a customer issue is caused by a system "
            "problem, outage, or other technical condition. "
            "Never invent technical details."
        ),

        tools=[system_status_tool],

        llm=llm,

        verbose=True,
    )