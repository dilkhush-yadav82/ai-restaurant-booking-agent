from crewai import Task
from agents.weather_agent import weather_agent

weather_task = Task(
    description=("""
        User request: {user_input}

        1. Extract location
        2. Use weather tool
        3. Suggest indoor/outdoor dining
        """
    ),

    expected_output="Weather summary + dining recommendation",

    agent=weather_agent
)