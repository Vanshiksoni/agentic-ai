from crewai import Task

def create_code_analysis_task(agent) -> Task:
    """Creates a concise code analysis task."""
    return Task(
        description=(
            "Use tools to analyze app.py, database.py, auth.py, and utils.py in 'sample_project'. "
            "Identify quality issues, code smells, and technical debt based on coding standards."
        ),
        expected_output="A list of code quality issues and technical debt found in each file.",
        agent=agent
    )

def create_architecture_analysis_task(agent) -> Task:
    """Creates a concise architecture analysis task."""
    return Task(
        description=(
            "Use tools to analyze the app.py, database.py, and auth.py in 'sample_project'. "
            "Identify architectural coupling, scalability bottlenecks, and security vulnerabilities."
        ),
        expected_output="A list of security risks, scalability concerns, and architectural issues.",
        agent=agent
    )

def create_technical_lead_task(agent) -> Task:
    """Creates a concise technical lead assessment task."""
    return Task(
        description=(
            "Review these findings:\nCode Analysis:\n{code_analysis_output}\n\nArchitecture Analysis:\n{architecture_analysis_output}\n\n"
            "First, print 'Analysis sufficiency: SUFFICIENT' (or INSUFFICIENT). "
            "Then, combine them into a Markdown report with sections: "
            "Executive Summary, Code Quality, Technical Debt, Architecture, Scalability, Security, Recommendations, Overall Assessment."
        ),
        expected_output="A complete Markdown technical assessment report starting with a sufficiency statement.",
        agent=agent
    )
