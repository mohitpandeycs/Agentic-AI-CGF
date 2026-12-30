import os
from datetime import datetime, timedelta
from pathlib import Path

from dotenv import load_dotenv
from agno.agent import Agent
from agno.models.google import Gemini
from agno.workflow import Workflow

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_DIR.mkdir(exist_ok=True)

MODEL_ID = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")


def calculate_event_budget(
    attendees: int,
    refreshment_cost_per_person: float,
    printing_cost: float,
    contingency_percent: float,
) -> dict:
    """Calculate the estimated event budget.

    Args:
        attendees: Expected number of attendees.
        refreshment_cost_per_person: Refreshment cost for one attendee.
        printing_cost: Total printing and stationery cost.
        contingency_percent: Contingency percentage, such as 10 for 10 percent.
    """
    refreshment_total = attendees * refreshment_cost_per_person
    subtotal = refreshment_total + printing_cost
    contingency = subtotal * (contingency_percent / 100)
    total = subtotal + contingency

    return {
        "attendees": attendees,
        "refreshments": round(refreshment_total, 2),
        "printing": round(printing_cost, 2),
        "contingency": round(contingency, 2),
        "estimated_total": round(total, 2),
    }


def check_schedule_conflicts(
    start_time: str,
    duration_minutes: int,
) -> dict:
    """Check a proposed event slot against existing sessions.

    Args:
        start_time: Proposed start time in 24-hour HH:MM format.
        duration_minutes: Planned event duration in minutes.
    """
    proposed_start = datetime.strptime(start_time, "%H:%M")
    proposed_end = proposed_start + timedelta(minutes=duration_minutes)

    existing_slots = [
        ("09:30", "10:30", "Cloud Fundamentals"),
        ("13:00", "14:00", "Cybersecurity Session"),
    ]

    conflicts = []

    for slot_start, slot_end, title in existing_slots:
        current_start = datetime.strptime(slot_start, "%H:%M")
        current_end = datetime.strptime(slot_end, "%H:%M")

        if proposed_start < current_end and proposed_end > current_start:
            conflicts.append(title)

    return {
        "proposed_slot": (
            f"{proposed_start.strftime('%H:%M')} - "
            f"{proposed_end.strftime('%H:%M')}"
        ),
        "conflicts": conflicts,
        "available": len(conflicts) == 0,
    }


def check_resource_availability(
    required_projectors: int,
    required_microphones: int,
) -> dict:
    """Check requested equipment against the available inventory.

    Args:
        required_projectors: Number of projectors required.
        required_microphones: Number of microphones required.
    """
    available_projectors = 2
    available_microphones = 3

    return {
        "projectors_available": available_projectors,
        "projectors_required": required_projectors,
        "microphones_available": available_microphones,
        "microphones_required": required_microphones,
        "available": (
            required_projectors <= available_projectors
            and required_microphones <= available_microphones
        ),
    }


def save_event_plan(plan: str) -> str:
    """Save the final event plan as Markdown.

    Args:
        plan: Complete event plan in Markdown.
    """
    output_path = OUTPUT_DIR / "event_plan.md"
    output_path.write_text(plan, encoding="utf-8")
    return f"Event plan saved: {output_path}"


planner = Agent(
    name="Event Planning Agent",
    model=Gemini(id=MODEL_ID),
    tools=[
        calculate_event_budget,
        check_schedule_conflicts,
        check_resource_availability,
        save_event_plan,
    ],
    instructions=[
        "Create practical technical event plans.",
        "Use the budget tool for all budget calculations.",
        "Check the proposed schedule and equipment requirements.",
        "Do not claim a slot or resource is available unless tools confirm it.",
        "If there is a conflict, recommend a realistic alternative.",
        "Include objectives, audience, agenda, resources, budget, and risks.",
        "Save the proposed plan using save_event_plan.",
    ],
    markdown=True,
)


reviewer = Agent(
    name="Event Quality Reviewer",
    model=Gemini(id=MODEL_ID),
    instructions=[
        "Review the event plan supplied to you.",
        "Check that objectives, agenda, schedule, budget, and resources agree.",
        "Identify missing details and operational risks.",
        "Do not invent tool results or claim external bookings were made.",
        "Return a corrected final plan and a short review checklist.",
    ],
    markdown=True,
)


event_workflow = Workflow(
    name="Technical Event Management Workflow",
    steps=[
        planner,
        reviewer,
    ],
)


if __name__ == "__main__":
    event_workflow.print_response(
        "Plan a 2-hour beginner AWS workshop for 80 students. Start at 11:00. "
        "Estimate refreshments at Rs. 50 per person, printing at Rs. 800, "
        "and contingency at 10 percent. We need one projector and two "
        "microphones. Include a hands-on session and a 10-minute Q&A. "
        "Check the schedule and equipment before finalizing.",
        stream=True,
    )
