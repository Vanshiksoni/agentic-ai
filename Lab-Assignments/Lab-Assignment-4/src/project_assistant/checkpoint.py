import json
import os
import sys
from pathlib import Path

CHECKPOINT_DIR = Path(__file__).resolve().parent.parent.parent / "checkpoints"
CHECKPOINT_FILE = CHECKPOINT_DIR / "state.json"

DEFAULT_STATE = {
    "completed_tasks": [],
    "last_successful_task": None,
    "status": "idle",
    "task_outputs": {}
}

def load_checkpoint() -> dict:
    """Loads the checkpoint state. Returns default state if file doesn't exist or is corrupted."""
    if not CHECKPOINT_FILE.exists():
        return dict(DEFAULT_STATE)
    
    try:
        with open(CHECKPOINT_FILE, "r", encoding="utf-8") as f:
            state = json.load(f)
            # Validate structure basic structure
            if not isinstance(state, dict) or "completed_tasks" not in state or "task_outputs" not in state:
                raise ValueError("Invalid checkpoint schema")
            return state
    except Exception as e:
        print(f"Warning: Corrupted checkpoint detected. Resetting checkpoint state. Error: {e}", file=sys.stderr)
        return dict(DEFAULT_STATE)

def save_checkpoint(completed_tasks: list[str], last_successful_task: str, status: str, task_outputs: dict[str, str]):
    """Saves the checkpoint state to checkpoints/state.json."""
    try:
        CHECKPOINT_DIR.mkdir(parents=True, exist_ok=True)
        state = {
            "completed_tasks": completed_tasks,
            "last_successful_task": last_successful_task,
            "status": status,
            "task_outputs": task_outputs
        }
        with open(CHECKPOINT_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=4)
    except Exception as e:
        print(f"Error saving checkpoint state: {e}", file=sys.stderr)

def clear_checkpoint():
    """Removes the checkpoint file to reset state."""
    try:
        if CHECKPOINT_FILE.exists():
            os.remove(CHECKPOINT_FILE)
    except Exception as e:
        print(f"Error clearing checkpoint: {e}", file=sys.stderr)

def trigger_simulated_failure(task_name: str):
    """Prints failure message, saves status as failed, and terminates execution."""
    print(f"\n[SIMULATED FAILURE] Triggered failure after task: '{task_name}'")
    # State is already saved by main runner before calling this function
    sys.exit(1)
