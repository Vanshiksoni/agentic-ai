import os
import json
import pytest
from pathlib import Path
from callbacks.callbacks import (
    log_agent_step,
    log_task_start,
    log_task_completion,
    log_tool_execution,
    log_crew_start,
    LOG_FILE_PATH
)

@pytest.fixture(autouse=True)
def clean_log():
    # Remove log file before and after test
    if LOG_FILE_PATH.exists():
        try:
            os.remove(LOG_FILE_PATH)
        except Exception:
            pass
    yield
    if LOG_FILE_PATH.exists():
        try:
            os.remove(LOG_FILE_PATH)
        except Exception:
            pass

def test_callback_logging_format():
    # Log a few events
    log_crew_start("test_crew")
    log_task_start("test_task")
    log_tool_execution("test_tool", 0.523, "completed", "read app.py")
    log_agent_step("test_agent", "Agent decides to read app.py")
    log_task_completion("test_task", 1.25, "Task completed successfully")
    
    assert LOG_FILE_PATH.exists()
    
    with open(LOG_FILE_PATH, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    assert len(lines) == 5
    
    # Parse first line (crew start)
    entry1 = json.loads(lines[0].strip())
    assert entry1["event_type"] == "crew"
    assert entry1["name"] == "test_crew"
    assert entry1["status"] == "started"
    assert "timestamp" in entry1
    assert "epoch_time" in entry1
    
    # Parse third line (tool execution)
    entry3 = json.loads(lines[2].strip())
    assert entry3["event_type"] == "tool"
    assert entry3["name"] == "test_tool"
    assert entry3["status"] == "completed"
    assert entry3["duration_seconds"] == 0.523
    assert entry3["details"] == "read app.py"
