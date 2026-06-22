import json
import ollama


llm_model = "gemma3:1b"


def _call_llm(prompt: str) -> str:
    response = ollama.chat(
        model=llm_model,
        messages=[{"role": "user", "content": prompt}]
    )
    return response["message"]["content"]


# =========================
# REQUIREMENTS
# =========================
def generate_requirements(project_idea):
    prompt = f"""
You are a senior software requirements engineer.

Generate:
1. Functional Requirements
2. Non-Functional Requirements

Project:
{project_idea}

Return structured bullet points.
"""
    return _call_llm(prompt)


# =========================
# ACTORS
# =========================
def generate_actors(project_idea):
    prompt = f"""
Identify actors involved in:

{project_idea}

Return ONLY a clean list of actors.
"""
    return _call_llm(prompt)


# =========================
# UML (STRUCTURED OUTPUT - FIXED)
# =========================
def generate_plantuml(project_idea):
    prompt = f"""
Generate UML diagrams for the project.

Project:
{project_idea}

Return STRICT format:

USE_CASE_DIAGRAM:
@startuml
...
@enduml

CLASS_DIAGRAM:
@startuml
...
@enduml

SEQUENCE_DIAGRAM:
@startuml
...
@enduml

ACTIVITY_DIAGRAM:
@startuml
...
@enduml

ER_DIAGRAM:
@startuml
...
@enduml

Rules:
- ONLY PlantUML code
- Must include all 5 sections
"""
    return _call_llm(prompt)


# =========================
# SRS (IMPROVED HUMAN ENGLISH OUTPUT)
# =========================
def generate_srs(project_idea):
    prompt = f"""
You are a senior software requirement engineer.

Write a COMPLETE Software Requirement Specification in SIMPLE ENGLISH (not JSON).

Include:
- Problem Statement
- Functional Requirements
- Non-Functional Requirements
- Actors
- User Stories
- Assumptions

Project:
{project_idea}

Do NOT return JSON.
Return well structured readable document text.
"""
    text = _call_llm(prompt)

    return {
        "document": text
    }