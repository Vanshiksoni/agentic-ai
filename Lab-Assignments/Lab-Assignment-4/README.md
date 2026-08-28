# Assignment 4 — Advanced CrewAI Workflows

This repository contains the implementation of **Assignment 4** for the Agentic AI laboratory.

The assignment demonstrates advanced concepts in **CrewAI-based multi-agent workflows**, including reasoning and planning, callbacks, checkpointing, failure recovery, and execution comparison.

---

## 📌 Assignment Overview

Assignment 4 is divided into three modules:

- **Assignment 4.1 — Advanced Multi-Agent Workflow**
- **Assignment 4.2 — Reasoning and Planning**
- **Assignment 4.3 — Callbacks, Checkpointing and Failure Recovery**

The project implements a multi-agent **Software Project Assistant** capable of analyzing a sample Python project using specialized agents and custom tools.

---

## 🏗️ Project Architecture

The workflow consists of three specialized agents:

### 1. Code Analyst

Analyzes the source code and identifies:

- Code quality issues
- Code smells
- Technical debt
- Potential security concerns
- Violations of coding standards

### 2. Architecture Analyst

Reviews the project from an architectural perspective and identifies:

- Architectural weaknesses
- Coupling issues
- Design problems
- Maintainability concerns
- Architectural improvements

### 3. Technical Lead

Synthesizes the previous analyses and produces a final technical assessment containing:

- Key findings
- Prioritized issues
- Recommended improvements
- Overall project assessment

---

## 🤖 Technologies Used

- **Python**
- **CrewAI**
- **LiteLLM**
- **Groq API**
- **Pydantic**
- **PyTest**
- **JSON / JSONL**
- **Virtual Environment (`venv`)**

---

# 📂 Project Structure

```text
Lab-Assignment-4/
│
├── src/
│   └── project_assistant/
│       ├── agents.py
│       ├── tasks.py
│       ├── main.py
│       ├── config.py
│       └── checkpoint.py
│
├── tools/
│   ├── __init__.py
│   └── project_tools.py
│
├── callbacks/
│   ├── __init__.py
│   └── callbacks.py
│
├── tests/
│   ├── test_callbacks.py
│   ├── test_checkpoint.py
│   └── test_tools.py
│
├── sample_project/
│   ├── app.py
│   ├── database.py
│   ├── auth.py
│   └── utils.py
│
├── checkpoints/
│   └── state.json
│
├── output/
│   ├── execution_log.jsonl
│   ├── final_report.md
│   └── comparison.md
│
├── run.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md