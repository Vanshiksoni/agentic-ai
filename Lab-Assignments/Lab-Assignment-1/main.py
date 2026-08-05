from src.crew import startup_crew


def main():
    print("\n" + "=" * 70)
    print("        CREWAI STARTUP ANALYSIS SYSTEM")
    print("=" * 70)

    startup_idea = input(
        "\nEnter your startup idea:\n> "
    ).strip()

    if not startup_idea:
        print("Please enter a startup idea.")
        return

    print("\nStarting CrewAI...")
    print("Agent 1: Startup Analyst")
    print("Agent 2: Startup Consultant")
    print("\n" + "-" * 70)

    result = startup_crew.kickoff(
        inputs={
            "startup_idea": startup_idea
        }
    )

    print("\n" + "=" * 70)
    print("                    FINAL OUTPUT")
    print("=" * 70)

    print(result)


if __name__ == "__main__":
    main()