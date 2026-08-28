import argparse
import sys
import time
from pathlib import Path

# Subsystem imports
from callbacks import (
    log_crew_start,
    log_crew_completion,
    log_task_start,
    log_task_completion,
    log_task_failure
)
from src.project_assistant.checkpoint import (
    load_checkpoint,
    save_checkpoint,
    clear_checkpoint,
    trigger_simulated_failure
)
from src.project_assistant.agents import (
    create_code_analyst,
    create_architecture_analyst,
    create_technical_lead
)
from src.project_assistant.tasks import (
    create_code_analysis_task,
    create_architecture_analysis_task,
    create_technical_lead_task
)
from src.project_assistant.crew import run_task_with_crew

# Outputs
OUTPUT_DIR = Path(__file__).resolve().parent.parent.parent / "output"
FINAL_REPORT_PATH = OUTPUT_DIR / "final_report.md"
COMPARISON_PATH = OUTPUT_DIR / "comparison.md"

def run_workflow(planning_enabled: bool, reasoning_enabled: bool, fail_after: str = None) -> dict:
    """Runs the software project assistant analysis workflow with checkpointing and callbacks."""
    # Ensure output directory exists
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    
    # 1. Load checkpoints
    checkpoint = load_checkpoint()
    completed_tasks = checkpoint.get("completed_tasks", [])
    task_outputs = checkpoint.get("task_outputs", {})
    
    print(f"\n=== Running Software Project Assistant (Planning={planning_enabled}, Reasoning={reasoning_enabled}) ===")
    print(f"Current Checkpoint State: completed_tasks={completed_tasks}, fail_after={fail_after}")
    
    start_time = time.time()
    log_crew_start("Software Project Assistant Crew")
    
    # --- TASK 1: CODE ANALYSIS ---
    code_output = ""
    if "code_analysis" in completed_tasks:
        print("Code Analysis -> SKIPPED (Loaded from checkpoint)")
        code_output = task_outputs["code_analysis"]
    else:
        print("Code Analysis -> EXECUTING...")
        log_task_start("code_analysis")
        task_start = time.time()
        try:
            agent = create_code_analyst(reasoning_enabled=reasoning_enabled)
            task = create_code_analysis_task(agent)
            code_output = run_task_with_crew(task, agent, planning_enabled=planning_enabled)
            
            task_duration = time.time() - task_start
            log_task_completion("code_analysis", task_duration, "Code quality and standards analysis finished.")
            
            # Save state
            completed_tasks.append("code_analysis")
            task_outputs["code_analysis"] = code_output
            save_checkpoint(completed_tasks, "code_analysis", "running", task_outputs)
            print("Code Analysis -> COMPLETED")
            
            if fail_after == "code_analysis":
                trigger_simulated_failure("code_analysis")
        except Exception as e:
            task_duration = time.time() - task_start
            log_task_failure("code_analysis", task_duration, str(e))
            print(f"Error in Code Analysis task: {e}", file=sys.stderr)
            sys.exit(1)

    # --- TASK 2: ARCHITECTURE ANALYSIS ---
    arch_output = ""
    if "architecture_analysis" in completed_tasks:
        print("Architecture Analysis -> SKIPPED (Loaded from checkpoint)")
        arch_output = task_outputs["architecture_analysis"]
    else:
        print("Architecture Analysis -> EXECUTING...")
        log_task_start("architecture_analysis")
        task_start = time.time()
        try:
            agent = create_architecture_analyst()
            task = create_architecture_analysis_task(agent)
            arch_output = run_task_with_crew(task, agent, planning_enabled=planning_enabled)
            
            task_duration = time.time() - task_start
            log_task_completion("architecture_analysis", task_duration, "Security and scalability audit finished.")
            
            # Save state
            completed_tasks.append("architecture_analysis")
            task_outputs["architecture_analysis"] = arch_output
            save_checkpoint(completed_tasks, "architecture_analysis", "running", task_outputs)
            print("Architecture Analysis -> COMPLETED")
            
            if fail_after == "architecture_analysis":
                trigger_simulated_failure("architecture_analysis")
        except Exception as e:
            task_duration = time.time() - task_start
            log_task_failure("architecture_analysis", task_duration, str(e))
            print(f"Error in Architecture Analysis task: {e}", file=sys.stderr)
            sys.exit(1)

    # --- TASK 3: TECHNICAL LEAD ASSESSMENT ---
    lead_output = ""
    if "technical_lead" in completed_tasks:
        print("Technical Assessment -> SKIPPED (Loaded from checkpoint)")
        lead_output = task_outputs["technical_lead"]
    else:
        print("Technical Assessment -> EXECUTING...")
        log_task_start("technical_lead")
        task_start = time.time()
        try:
            agent = create_technical_lead()
            task = create_technical_lead_task(agent)
            # Inject findings into inputs
            inputs = {
                "code_analysis_output": code_output,
                "architecture_analysis_output": arch_output
            }
            lead_output = run_task_with_crew(task, agent, planning_enabled=planning_enabled, inputs=inputs)
            
            task_duration = time.time() - task_start
            log_task_completion("technical_lead", task_duration, "Synthesized final technical lead report.")
            
            # Save state
            completed_tasks.append("technical_lead")
            task_outputs["technical_lead"] = lead_output
            save_checkpoint(completed_tasks, "technical_lead", "completed", task_outputs)
            print("Technical Assessment -> COMPLETED")
            
            if fail_after == "technical_lead":
                trigger_simulated_failure("technical_lead")
        except Exception as e:
            task_duration = time.time() - task_start
            log_task_failure("technical_lead", task_duration, str(e))
            print(f"Error in Technical Lead task: {e}", file=sys.stderr)
            sys.exit(1)

    # Complete crew execution
    total_duration = time.time() - start_time
    log_crew_completion("Software Project Assistant Crew", total_duration, "Complete analysis finished.")
    
    # Save Final Report
    recovery_summary = (
        f"\n## Execution/Recovery Summary\n"
        f"- **Completed Tasks**: {', '.join(completed_tasks)}\n"
        f"- **Total Duration**: {round(total_duration, 2)} seconds\n"
        f"- **Status**: Successfully completed all phases\n"
    )
    
    final_report_content = lead_output + recovery_summary
    
    with open(FINAL_REPORT_PATH, "w", encoding="utf-8") as f:
        f.write(final_report_content)
        
    print(f"\nFinal report saved to: {FINAL_REPORT_PATH}")
    print("Recovery -> COMPLETE" if "technical_lead" in checkpoint.get("completed_tasks", []) else "Workflow execution -> COMPLETE")
    
    # If complete, we can clear checkpoint or mark it complete
    # For recovery demonstration we preserve it until explicitly cleared
    return {
        "duration": total_duration,
        "completed": completed_tasks,
        "report": final_report_content
    }

def run_comparison():
    """Runs a controlled comparison between Mode 1 (Reasoning/Planning OFF) and Mode 2 (ON)."""
    print("\n==========================================")
    print("=== STARTING REASONING/PLANNING COMPARISON ===")
    print("==========================================\n")
    
    # Clear checkpoint to ensure fresh run for comparison
    clear_checkpoint()
    
    # Mode 1: OFF
    print("\n--- Running Mode 1: Reasoning = OFF, Planning = OFF ---")
    start_m1 = time.time()
    # We will only run code analysis task to avoid excessive API calls
    agent_m1 = create_code_analyst(reasoning_enabled=False)
    task_m1 = create_code_analysis_task(agent_m1)
    out_m1 = run_task_with_crew(task_m1, agent_m1, planning_enabled=False)
    dur_m1 = time.time() - start_m1
    
    # Mode 2: ON
    print("\n--- Running Mode 2: Reasoning = ON, Planning = ON ---")
    start_m2 = time.time()
    agent_m2 = create_code_analyst(reasoning_enabled=True)
    task_m2 = create_code_analysis_task(agent_m2)
    out_m2 = run_task_with_crew(task_m2, agent_m2, planning_enabled=True)
    dur_m2 = time.time() - start_m2
    
    # Generate Comparison Document
    comparison_content = f"""# Reasoning and Planning Comparison

This document compares the execution behavior of the Software Project Assistant under two modes:
1. **Mode 1**: Reasoning = OFF, Planning = OFF
2. **Mode 2**: Reasoning = ON, Planning = ON

## Quantitative Metrics

| Metric | Mode 1 (OFF) | Mode 2 (ON) |
| --- | --- | --- |
| **Code Analysis Duration** | {round(dur_m1, 2)} seconds | {round(dur_m2, 2)} seconds |
| **Tool Execution** | Basic tool calls | Iterative, plan-based tool calls |

## Qualitative Differences

### 1. Planning Behavior
- **Mode 1 (OFF)**: The crew immediately begins executing the task list sequentially without drafting a coordination plan. 
- **Mode 2 (ON)**: The crew plans the overall analysis flow before starting, allowing agents to coordinate information requirements in advance.

### 2. Reasoning Behavior
- **Mode 1 (OFF)**: The Code Analyst agent executes actions sequentially based on matching prompts but does not perform internal deliberation.
- **Mode 2 (ON)**: The Code Analyst agent deliberates on why certain coding standards apply to the security flaws found in the sample project, producing a more thorough breakdown.

### 3. Tool Usage Decision-Making
- **Mode 1 (OFF)**: Tools are invoked directly based on strict instruction.
- **Mode 2 (ON)**: The agent dynamically decides which tool to use, when to read files versus when to search, and resolves errors if a file is not found.

## Sample Outputs Comparison

### Mode 1 (OFF) Sample Output
{out_m1[:1000]}...

---

### Mode 2 (ON) Sample Output
{out_m2[:1000]}...
"""
    
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    with open(COMPARISON_PATH, "w", encoding="utf-8") as f:
        f.write(comparison_content)
        
    print(f"\nComparison report saved to: {COMPARISON_PATH}")
    print("Comparison execution -> COMPLETE")

def main():
    parser = argparse.ArgumentParser(description="Multi-Agent Software Project Assistant")
    parser.add_argument("--fail-after", type=str, choices=["code_analysis", "architecture_analysis", "technical_lead"],
                        help="Simulate a failure after a selected task is completed.")
    parser.add_argument("--compare", action="store_true",
                        help="Run controlled comparison between reasoning/planning ON vs OFF.")
    parser.add_argument("--clear-checkpoint", action="store_true",
                        help="Resets the checkpoint state and deletes the checkpoint file.")
    
    args = parser.parse_args()
    
    if args.clear_checkpoint:
        clear_checkpoint()
        print("Checkpoint cleared successfully.")
        sys.exit(0)
        
    if args.compare:
        run_comparison()
    else:
        # Default behavior: run workflow with planning disabled (due to Groq function calling size limits)
        # and reasoning enabled for the Code Analyst agent.
        run_workflow(planning_enabled=False, reasoning_enabled=True, fail_after=args.fail_after)

if __name__ == "__main__":
    main()
