from crewai.tools import tool

@tool("Restaurant Finder Tool")
def find_restaurants(location: str, cuisine: str) -> str:
    """
    FAKE API → returns dummy restaurant data
    In real world → Google Places / Zomato API
    """

    return f"""
    Top {cuisine} restaurants in {location}:

    1. Italian Bistro (Indoor, Rating 4.5)
    2. Sky Lounge (Outdoor, Rating 4.2)
    3. Cozy Corner (Indoor, Rating 4.3)
    4. Food Haven (Outdoor, Rating 4.4)
    5. Urban Spice (Indoor, Rating 4.1)
    6. Garden Dine (Outdoor, Rating 4.6)
    7. Royal Treat (Indoor, Rating 4.3)
    8. City Lights (Outdoor, Rating 4.2)
    9. Flavor Hub (Indoor, Rating 4.4)
    10. Sunset Grill (Outdoor, Rating 4.5)
    """