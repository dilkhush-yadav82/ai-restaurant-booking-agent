from crewai import Task
from agents.preference_agent import preference_agent

extract_preferences_task = Task(
    description=("""
            User request: {user_input}

            Extract:
            - location
            - cuisine
            - number of people
            - time

            Return clearly.
            """),

    expected_output=(
        "Structured output with:\n"
        "- Location\n- Cuisine\n- People count\n- Time"
    ),

    agent=preference_agent
)