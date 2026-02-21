from crewai import Crew

from tasks.preference_task import extract_preferences_task
from tasks.weather_task import weather_task
from tasks.booking_task import booking_task

from agents.preference_agent import preference_agent
from agents.weather_agent import weather_agent
from agents.booking_agent import booking_agent

# 🔥 TASK ORDER MATTERS (dependency-based)
restaurant_crew = Crew(
    agents=[
        preference_agent,
        weather_agent,
        booking_agent
    ],

    tasks=[
        extract_preferences_task,  # Step 1
        weather_task,              # Step 2 (needs location)
        booking_task              # Step 3
    ],

    verbose=True
)