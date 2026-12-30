import asyncio

from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team
from dotenv import load_dotenv

load_dotenv()

MODEL_ID = "openai/gpt-oss-120b"


# Tools: each one holds a different set of clues
def check_cctv(reason: str) -> str:
    """Read the CCTV records.

    Args:
        reason: Why you are checking, in a few words.
    """
    return (
        "4:00 PM trophy is on the lab table. "
        "4:20 PM Ravi leaves the college and does not return. "
        "4:30 PM someone with a big bag walks to the lab, face not visible. "
        "4:45 PM trophy is missing."
    )


def check_door_log(reason: str) -> str:
    """Read the lab door card records.

    Args:
        reason: Why you are checking, in a few words.
    """
    return (
        "4:31 PM lab door opened with card 103. "
        "Card owners: 101 Ravi, 102 Sneha, 103 Aman."
    )


def check_statements(reason: str) -> str:
    """Read what people said.

    Args:
        reason: Why you are checking, in a few words.
    """
    return (
        "Aman: I was in the library from 2 PM to 5 PM. "
        "Librarian: Aman left the library at 4:15 PM. "
        "Canteen owner: Sneha was in the canteen from 4:25 PM to 5 PM."
    )


def make_detective(name, tool):
    """Create one team member with one tool."""
    return Agent(
        name=name,
        role=f"Examine clues using {tool.__name__}",
        model=Groq(id=MODEL_ID, max_retries=5),
        tools=[tool],
        instructions=["Report only the facts from your tool", "Under 60 words"],
    )


cctv = make_detective("CCTV Expert", check_cctv)
security = make_detective("Security Expert", check_door_log)
interviewer = make_detective("Interviewer", check_statements)

team = Team(
    name="Detective Team",
    model=Groq(id=MODEL_ID, max_retries=5),
    members=[cctv, security, interviewer],
    instructions=[
        "You are the chief detective",
        "Ask all three members for their clues in the same step",
        "Show a timeline table",
        "Name the most likely suspect and explain the reason",
        "Say what is still not proven",
    ],
    markdown=True,
    show_members_responses=True,
)

SHOW = {"stream": True, "show_full_reasoning": True,
        "stream_intermediate_steps": True}

CLUES = {
    "1": (cctv, "Check the CCTV and report the clues."),
    "2": (security, "Read the lab door card records."),
    "3": (interviewer, "Tell us what people said."),
}

SUSPECTS = {"1": "Ravi", "2": "Sneha", "3": "Aman"}

MENU = """
========== DETECTIVE MENU ==========
1. Check CCTV
2. Read lab door card log
3. Read what people said
4. Ask the chief detective (whole team)
5. Accuse a suspect
0. Quit
====================================
"""


def accuse():
    """Let the player name the culprit. Returns True if correct."""
    print("\n1. Ravi\n2. Sneha\n3. Aman")
    pick = input("Who took the trophy? (1-3): ").strip()
    if pick not in SUSPECTS:
        print("Please type 1, 2 or 3.")
        return False
    if SUSPECTS[pick] == "Aman":
        print("\nWell done! The clues point to Aman.")
        print("Think: is a card record enough to prove it?")
        return True
    print(f"\nThe clues do not point to {SUSPECTS[pick]}. Look again!")
    return False


def play():
    print("\nThe hackathon trophy is missing from the lab!")
    print("Suspects: Ravi, Sneha and Aman.")

    while True:
        print(MENU)
        choice = input("Enter your choice: ").strip()

        if choice in CLUES:
            agent, question = CLUES[choice]
            print("\nDetective is working, please wait...")
            agent.print_response(question, **SHOW)
        elif choice == "4":
            print("\nThe whole team is investigating, please wait...")
            asyncio.run(team.aprint_response(
                "Who took the hackathon trophy from the lab?", **SHOW))
        elif choice == "5":
            if accuse():
                break
        elif choice == "0":
            print("Goodbye, detective!")
            break
        else:
            print("Invalid choice. Please type a number from the menu.")


if __name__ == "__main__":
    play()