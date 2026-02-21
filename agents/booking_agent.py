from crewai import Agent, LLM
from tools.restaurant_tool import find_restaurants
from tools.booking_tool import book_restaurant

llm = LLM(
    model="gpt-4o-mini",
    temperature=0
)

booking_agent = Agent(
    role="Restaurant Booking Specialist",

    goal="Select best restaurant and complete booking",

    backstory="Expert in selecting restaurants based on preferences and conditions",

    llm=llm,

    # 🔥 MULTIPLE TOOLS
    tools=[find_restaurants, book_restaurant],

    verbose=True
)