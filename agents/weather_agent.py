from crewai import Agent, LLM
from tools.weather_tool import get_weather

llm = LLM(
    model="gpt-4o-mini",
    temperature=0
)

weather_agent = Agent(
    role="Weather Advisor",

    goal="Analyze weather and suggest indoor or outdoor dining",

    backstory="Expert in weather-based recommendations for dining",

    llm=llm,

    # 🔥 TOOL used here
    tools=[get_weather],

    verbose=True
)