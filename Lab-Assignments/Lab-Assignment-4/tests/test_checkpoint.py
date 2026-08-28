import os
import json
import pytest
from src.project_assistant.checkpoint import (
    load_checkpoint,
    save_checkpoint,
    clear_checkpoint,
    CHECKPOINT_FILE,
    DEFAULT_STATE
)

@pytest.fixture(autouse=True)
def setup_teardown_checkpoint():
    # Make sure we clean up any pre-existing checkpoint before and after tests
    clear_checkpoint()
    yield
    clear_checkpoint()

def test_load_no_checkpoint():
    state = load_checkpoint()
    assert state == DEFAULT_STATE

def test_save_and_load_checkpoint():
    completed = ["code_analysis"]
    last = "code_analysis"
    status = "running"
    outputs = {"code_analysis": "sample code quality issues details"}
    
    save_checkpoint(completed, last, status, outputs)
    
    state = load_checkpoint()
    assert state["completed_tasks"] == completed
    assert state["last_successful_task"] == last
    assert state["status"] == status
    assert state["task_outputs"] == outputs

def test_malformed_checkpoint_json():
    # Write invalid JSON
    CHECKPOINT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CHECKPOINT_FILE, "w", encoding="utf-8") as f:
        f.write("{invalid_json: test}")
        
    state = load_checkpoint()
    # Should revert to default state and print warning
    assert state == DEFAULT_STATE

def test_malformed_checkpoint_schema():
    # Write valid JSON but missing schema fields
    CHECKPOINT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CHECKPOINT_FILE, "w", encoding="utf-8") as f:
        json.dump({"random_key": "some_value"}, f)
        
    state = load_checkpoint()
    # Should revert to default state
    assert state == DEFAULT_STATE
