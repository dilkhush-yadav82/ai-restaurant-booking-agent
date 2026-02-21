from crew import restaurant_crew

def run():
    """
    Main function to take user input from console
    and pass it to CrewAI agents
    """

    # 🔹 Take input from user
    user_input = input("🍽️  Where u wanna Go sir : ")

    # 🔹 Run CrewAI pipeline
    result = restaurant_crew.kickoff(
        inputs={"user_input": user_input}  # IMPORTANT: key must match your tasks
    )

    # 🔹 Print final result
    print("\n✅ FINAL OUTPUT:")
    print(result)


# 🔹 Entry point
if __name__ == "__main__":
    run()