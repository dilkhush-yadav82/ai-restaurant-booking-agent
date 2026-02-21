from crewai import Task
from agents.booking_agent import booking_agent

booking_task = Task(
    description=("""
        User request: {user_input}

        1. Understand cuisine, location, people, time
        2. Consider weather
        3. Find best restaurant
        4. Book table

        Return final booking confirmation."""
    ),

    expected_output="Final booking confirmation",

    agent=booking_agent
)