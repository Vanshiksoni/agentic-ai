import sys
from crewai import Crew, Process
from crewai.knowledge.knowledge import Knowledge
from crewai.knowledge.source.text_file_knowledge_source import TextFileKnowledgeSource
from src.project_assistant.config import llm

# Crew-level Knowledge Configuration
try:
    project_reqs_source = TextFileKnowledgeSource(file_paths=["project_requirements.txt"])
    tech_stack_source = TextFileKnowledgeSource(file_paths=["technology_stack.txt"])
    
    crew_knowledge = Knowledge(
        collection_name="crew_project_knowledge",
        sources=[project_reqs_source, tech_stack_source],
        embedder={
            "provider": "onnx",
            "config": {}
        }
    )
except Exception as e:
    print(f"Warning: Could not load crew-level knowledge: {e}", file=sys.stderr)
    crew_knowledge = None

def run_task_with_crew(task, agent, planning_enabled: bool = True, inputs: dict = None) -> str:
    """Assembles a single-agent, single-task Crew to execute a task, attaching crew-level knowledge and planning config."""
    # Pass knowledge directly to Crew
    crew = Crew(
        agents=[agent],
        tasks=[task],
        process=Process.sequential,
        planning=planning_enabled,
        planning_llm=llm if planning_enabled else None,
        knowledge=crew_knowledge,
        verbose=True
    )
    
    # Kickoff the execution and return results as string
    result = crew.kickoff(inputs=inputs)
    return str(result)
