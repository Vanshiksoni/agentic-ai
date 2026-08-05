from crewai import Crew, Process

from .agents import startup_analyst, startup_consultant
from .tasks import startup_analysis_task, startup_pitch_task


# Create the CrewAI workflow
startup_crew = Crew(
    agents=[
        startup_analyst,
        startup_consultant,
    ],

    tasks=[
        startup_analysis_task,
        startup_pitch_task,
    ],

    # Agent 1 runs first, then Agent 2
    process=Process.sequential,

    verbose=True,
)