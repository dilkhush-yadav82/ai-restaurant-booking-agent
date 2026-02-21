from crewai.tools import tool

@tool("Booking Tool")
def book_restaurant(name: str, time: str, people: int) -> str:
    """
    FAKE booking API
    Simulates reservation system
    """

    return f"✅ Booking confirmed at {name} for {people} people at {time}"