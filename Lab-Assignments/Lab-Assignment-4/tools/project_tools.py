import os
import time
from pathlib import Path
from functools import wraps
from crewai.tools import tool
from callbacks import log_tool_execution

# Base sample project directory path (absolute resolved path)
BASE_DIR = Path(__file__).resolve().parent.parent / "sample_project"
BASE_DIR = BASE_DIR.resolve()

def _check_safety(target_path: Path) -> tuple[bool, str]:
    """Helper to check if target_path is within the BASE_DIR boundary and prevent traversal."""
    try:
        resolved_target = target_path.resolve()
        if not str(resolved_target).startswith(str(BASE_DIR)):
            return False, f"Access denied: Path '{target_path}' lies outside the sample_project directory."
        return True, ""
    except Exception as e:
        return False, f"Invalid path checking error: {e}"

def logged_tool(func):
    """Decorator to log tool execution metrics resiliently."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        tool_name = func.__name__
        try:
            result = func(*args, **kwargs)
            duration = time.time() - start_time
            log_tool_execution(tool_name, duration, "completed", f"args={args} kwargs={kwargs}")
            return result
        except Exception as e:
            duration = time.time() - start_time
            log_tool_execution(tool_name, duration, "failed", str(e))
            raise e
    return wrapper

@tool("Read Project File")
@logged_tool
def read_project_file(file_path: str) -> str:
    """Reads the contents of a specific file inside the sample_project directory.

    Args:
        file_path: The relative file path (e.g. 'app.py' or 'database.py').
    """
    target_path = (BASE_DIR / file_path)
    is_safe, error_msg = _check_safety(target_path)
    if not is_safe:
        return error_msg
    
    if not target_path.exists():
        return f"Error: File '{file_path}' does not exist."
    if not target_path.is_file():
        return f"Error: Path '{file_path}' is not a file."
        
    try:
        file_size = target_path.stat().st_size
        if file_size > 50000:
            return f"Error: File '{file_path}' is too large to read (limit 50KB)."
            
        with open(target_path, "r", encoding="utf-8", errors="replace") as f:
            return f.read()
    except Exception as e:
        return f"Error reading file '{file_path}': {e}"

@tool("Search Project")
@logged_tool
def search_project(query: str) -> str:
    """Searches the contents and names of files within the sample_project directory for a query string.

    Args:
        query: The text/pattern to look for in the code.
    """
    if not query:
        return "Error: Empty search query."
        
    results = []
    try:
        for root, dirs, files in os.walk(BASE_DIR):
            for file in files:
                file_path = Path(root) / file
                is_safe, _ = _check_safety(file_path)
                if not is_safe:
                    continue
                
                rel_path = file_path.relative_to(BASE_DIR)
                
                try:
                    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
                        lines = f.readlines()
                        
                    file_matched = False
                    for idx, line in enumerate(lines):
                        if query.lower() in line.lower():
                            if not file_matched:
                                results.append(f"\n--- Matches in {rel_path} ---")
                                file_matched = True
                            results.append(f"Line {idx+1}: {line.strip()}")
                except Exception:
                    continue
                    
        if not results:
            return f"No matches found for query: '{query}'"
        return "\n".join(results)
    except Exception as e:
        return f"Error searching project: {e}"
