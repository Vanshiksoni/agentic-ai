# Lab Assignment 1 — Startup Evaluation & Investor Pitch

## Objective

Build a two-agent AI system using **CrewAI** to evaluate a hypothetical startup idea and generate an investor pitch.

## Agents

* **Startup Analyst** — Evaluates feasibility, market need, uniqueness, strengths, weaknesses, risks, and business potential.
* **Startup Consultant** — Uses the analyst's report to generate an elevator pitch and an 8–10 slide pitch deck outline.

## Workflow

```text
Startup Idea
     ↓
Startup Analyst
     ↓
Analysis Report
     ↓
Startup Consultant
     ↓
Elevator Pitch + Pitch Deck
```

## Technologies

* Python
* CrewAI
* Groq
* LiteLLM

## Run

```bash
pip install -r requirements.txt
python main.py
```

Requires a `GROQ_API_KEY` in the `.env` file.

## Output

* Startup Analysis
* Investor Elevator Pitch
* 8–10 Slide Pitch Deck Outline
