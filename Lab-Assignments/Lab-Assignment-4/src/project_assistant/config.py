import os
import sys
import time
from pathlib import Path
from dotenv import load_dotenv
import litellm
from crewai import LLM

# Intercept and wrap litellm.completion to dynamically strip unsupported prompt-caching
# parameters and automatically retry on rate limit errors with exponential backoff.
original_completion = litellm.completion

# Sentinel: populated after dotenv loads (see bottom of this file)
_groq_backup_key: str | None = None

def fix_tool_arguments(response):
    try:
        choices = getattr(response, "choices", None)
        if not choices:
            return
        message = getattr(choices[0], "message", None)
        if not message:
            return
        tool_calls = getattr(message, "tool_calls", None)
        if not tool_calls:
            return
            
        for tool_call in tool_calls:
            function = getattr(tool_call, "function", None)
            if function:
                arguments = getattr(function, "arguments", None)
                if arguments:
                    import json
                    try:
                        args = json.loads(arguments)
                        if isinstance(args, dict):
                            modified = False
                            for k, v in args.items():
                                if isinstance(v, str):
                                    if v.lower() == "true":
                                        args[k] = True
                                        modified = True
                                    elif v.lower() == "false":
                                        args[k] = False
                                        modified = True
                            if modified:
                                function.arguments = json.dumps(args)
                    except json.JSONDecodeError:
                        pass
    except Exception:
        pass

def custom_completion(*args, **kwargs):
    if "messages" in kwargs:
        is_planning = False
        is_reasoning = False
        for msg in kwargs["messages"]:
            if isinstance(msg, dict):
                msg.pop("cache_breakpoint", None)
                msg.pop("cache_control", None)
                content = msg.get("content", "") or ""
                if "Task Execution Planner" in content or "Planner agent for crew planning" in content or "PlannerTaskPydanticOutput" in content:
                    is_planning = True
                if "create_reasoning_plan" in content:
                    is_reasoning = True
                    
        # Check tools list: detect create_reasoning_plan and patch its ready schema
        # so Groq accepts the string "True"/"False" the Qwen model generates.
        # fix_tool_arguments() (on the response) then converts it back to a real bool.
        tools = kwargs.get("tools") or []
        for tool in tools:
            if isinstance(tool, dict) and tool.get("type") == "function":
                func_def = tool.get("function", {})
                if func_def.get("name") == "create_reasoning_plan":
                    is_reasoning = True
                    # Patch: change ready from boolean to string so Groq won't
                    # reject the model's "True"/"False" string output at validation time.
                    props = func_def.get("parameters", {}).get("properties", {})
                    if "ready" in props and props["ready"].get("type") == "boolean":
                        props["ready"] = {
                            "type": "string",
                            "description": props["ready"].get("description", "Whether the agent is ready."),
                            "enum": ["True", "False"],
                        }
                    
        # Inject planner brevity constraint
        if is_planning:
            for msg in reversed(kwargs["messages"]):
                if isinstance(msg, dict) and msg.get("role") == "user":
                    msg["content"] += (
                        "\n\nIMPORTANT: You MUST keep the generated plan extremely brief. "
                        "Do not write detailed step-by-step paragraphs or describe tool details. "
                        "Limit the plan for each task to a single short sentence (under 15 words). "
                        "Failure to comply will cause the output to be truncated."
                    )
                    break
                    
        # Inject reasoning brevity constraint
        if is_reasoning:
            for msg in reversed(kwargs["messages"]):
                if isinstance(msg, dict) and msg.get("role") == "user":
                    msg["content"] += (
                        "\n\nIMPORTANT: Keep the reasoning plan extremely concise. "
                        "Limit the plan to at most 3 simple steps. "
                        "Do not add redundant steps or search tool calls."
                    )
                    break
                
    # Retry loop: ONLY retry on 429 rate-limit errors.
    # A 400 tool_use_failed is a deterministic schema error — retrying wastes TPM.
    max_attempts = 5
    for attempt in range(max_attempts):
        try:
            res = original_completion(*args, **kwargs)
            fix_tool_arguments(res)
            return res
        except (litellm.exceptions.RateLimitError, Exception) as e:
            err_msg = str(e)
            # Distinguish 400 schema/validation failures from 429 rate limits
            is_tool_use_failed = (
                "tool_use_failed" in err_msg or
                "tool call validation failed" in err_msg
            )
            is_rate_limit = (
                not is_tool_use_failed and (
                    isinstance(e, litellm.exceptions.RateLimitError) or
                    "rate_limit" in err_msg.lower() or
                    "limit reached" in err_msg.lower() or
                    "429" in err_msg
                )
            )
            if is_tool_use_failed:
                # Schema validation failure: do NOT retry, raise immediately
                print(f"\n[Schema Error] Tool call validation failed (400). Not retrying.")
                raise e
            elif is_rate_limit and attempt < max_attempts - 1:
                # TPM rate limit: rotate to backup key if available, then sleep
                if _groq_backup_key and kwargs.get("api_key") != _groq_backup_key:
                    kwargs["api_key"] = _groq_backup_key
                    print(f"\n[Rate Limit] Primary key exhausted. Rotating to backup key. Retrying in 5s...")
                    time.sleep(5.0)
                else:
                    sleep_time = 15.0 + (attempt * 5.0)
                    print(f"\n[Rate Limit] Groq TPM limit reached. Retrying in {sleep_time}s... (Attempt {attempt+1}/{max_attempts})")
                    time.sleep(sleep_time)
            else:
                raise e

litellm.completion = custom_completion
litellm.drop_params = True

# Load environment variables from .env in the project directory
env_path = Path(__file__).resolve().parent.parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Primary and optional backup Groq API keys
groq_api_key = os.environ.get("GROQ_API_KEY")
if not groq_api_key:
    print("Error: Missing GROQ_API_KEY. Add it to .env and run again.", file=sys.stderr)
    sys.exit(1)

# Optional second key for automatic rotation when the primary key hits TPM limits
_groq_backup_key = os.environ.get("GROQ_API_KEY_2") or None
if _groq_backup_key:
    print(f"[Config] Backup Groq API key loaded. Will rotate on rate-limit.")

# Model configuration
model_name = os.environ.get("MODEL", "groq/qwen/qwen3.6-27b")

try:
    # Initialize the LLM config for CrewAI
    llm = LLM(
        model=model_name,
        api_key=groq_api_key,
        temperature=0.1,
        max_tokens=4096
    )
except Exception as e:
    print(f"Error configuring LLM with model '{model_name}': {e}", file=sys.stderr)
    sys.exit(1)
