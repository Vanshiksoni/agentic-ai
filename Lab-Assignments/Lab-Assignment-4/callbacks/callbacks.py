import json
import time
from pathlib import Path

# Paths
LOG_FILE_PATH = Path(__file__).resolve().parent.parent / "output" / "execution_log.jsonl"

def _append_log(event_type: str, name: str, status: str, duration: float = 0.0, details: str = ""):
    """Resilient append-style logging in JSON Lines format."""
    try:
        # Create output dir if not exists
        LOG_FILE_PATH.parent.mkdir(parents=True, exist_ok=True)
        
        log_entry = {
            "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime()),
            "epoch_time": time.time(),
            "event_type": event_type,
            "name": name,
            "status": status,
            "duration_seconds": round(duration, 4),
            "details": details
        }
        
        with open(LOG_FILE_PATH, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry) + "\n")
    except Exception as e:
        # Prevent logging errors from crashing the application
        import sys
        print(f"resilient_logging_error: Callback logging failed: {e}", file=sys.stderr)

# Resilient wrappers/callback hook functions

def log_agent_step(agent_name: str, step_details: str):
    """Callback for agent execution steps."""
    # This can be used in Agent's step_callback
    _append_log(
        event_type="agent",
        name=agent_name,
        status="step",
        details=str(step_details)[:300]  # truncate huge text
    )

def log_task_start(task_name: str):
    """Log when a task is about to start."""
    _append_log(
        event_type="task",
        name=task_name,
        status="started"
    )

def log_task_completion(task_name: str, duration: float, result_summary: str = ""):
    """Log when a task finishes successfully."""
    _append_log(
        event_type="task",
        name=task_name,
        status="completed",
        duration=duration,
        details=result_summary[:200]
    )

def log_task_failure(task_name: str, duration: float, error_msg: str):
    """Log when a task fails."""
    _append_log(
        event_type="task",
        name=task_name,
        status="failed",
        duration=duration,
        details=error_msg[:200]
    )

def log_tool_execution(tool_name: str, duration: float, status: str, details: str = ""):
    """Log tool executions."""
    _append_log(
        event_type="tool",
        name=tool_name,
        status=status,
        duration=duration,
        details=details[:200]
    )

def log_crew_start(crew_name: str):
    """Log crew execution start."""
    _append_log(
        event_type="crew",
        name=crew_name,
        status="started"
    )

def log_crew_completion(crew_name: str, duration: float, details: str = ""):
    """Log crew execution completion."""
    _append_log(
        event_type="crew",
        name=crew_name,
        status="completed",
        duration=duration,
        details=details[:200]
    )
