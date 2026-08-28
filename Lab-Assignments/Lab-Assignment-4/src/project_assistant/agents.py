import sys
from crewai import Agent
from crewai.agent.planning_config import PlanningConfig
from crewai.knowledge.knowledge import Knowledge
from crewai.knowledge.source.text_file_knowledge_source import TextFileKnowledgeSource
from src.project_assistant.config import llm
from tools.project_tools import read_project_file, search_project
from callbacks.callbacks import log_agent_step


# Named callbacks to satisfy serialization
def code_analyst_step_callback(step):
    log_agent_step("Code Analyst", str(step))

def architecture_analyst_step_callback(step):
    log_agent_step("Architecture Analyst", str(step))

def technical_lead_step_callback(step):
    log_agent_step("Technical Lead", str(step))

# Agent-level Knowledge Configuration
try:
    code_analyst_source = TextFileKnowledgeSource(file_paths=["coding_standards.txt"])
    code_analyst_knowledge = Knowledge(
        collection_name="coding_standards",
        sources=[code_analyst_source],
        embedder={
            "provider": "onnx",
            "config": {}
        }
    )
except Exception as e:
    print(f"Warning: Could not load agent-level knowledge: {e}", file=sys.stderr)
    code_analyst_knowledge = None

def create_code_analyst(reasoning_enabled: bool = True) -> Agent:
    """Creates a concise Code Analyst agent."""
    return Agent(
        role="Code Analyst",
        goal="Identify code-quality issues and technical debt in sample_project using coding standards.",
        backstory="A code reviewer checking standards compliance.",
        llm=llm,
        tools=[read_project_file, search_project],
        knowledge=code_analyst_knowledge,
        verbose=True,
        reasoning=reasoning_enabled,
        max_iter=15,
        # Cap the reasoning refinement loop: 2 attempts max (initial + 1 refine)
        # Without this, _refine_plan_if_needed loops until ready=True, burning TPM
        planning_config=PlanningConfig(max_attempts=2) if reasoning_enabled else None,
        step_callback=code_analyst_step_callback
    )

def create_architecture_analyst() -> Agent:
    """Creates a concise Architecture Analyst agent."""
    return Agent(
        role="Architecture Analyst",
        goal="Audit architecture, security, and scalability in sample_project.",
        backstory="A systems architect reviewing design flaws.",
        llm=llm,
        tools=[read_project_file, search_project],
        verbose=True,
        max_iter=15,
        step_callback=architecture_analyst_step_callback
    )

def create_technical_lead() -> Agent:
    """Creates a concise Technical Lead agent."""
    return Agent(
        role="Technical Lead",
        goal="Review analyses, check sufficiency, and write final assessment report.",
        backstory="An engineering manager writing project assessments.",
        llm=llm,
        verbose=True,
        max_iter=15,
        step_callback=technical_lead_step_callback
    )
