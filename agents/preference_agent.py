from crewai import Agent, LLM

# LLM setup (same as your stock project)
llm = LLM(
    model="gpt-4o-mini",
    temperature=0
)

preference_agent = Agent(
    role="User Preference Analyst",

    # What this agent should do
    goal="Extract user preferences like location, cuisine, number of people, and time",

    # Background for better reasoning
    backstory="Expert in understanding user dining needs and extracting structured info",

    llm=llm,
    verbose=True
)