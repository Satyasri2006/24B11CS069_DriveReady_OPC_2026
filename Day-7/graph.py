
from typing import Literal
from typing_extensions import TypedDict

from pydantic import BaseModel, Field

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import llm, save_booking


# ---------------------------------------
# 1. Pydantic model
# ---------------------------------------

class PetBooking(BaseModel):
    """Structured spa booking information."""

    customer_name: str = Field(
        description="Customer's full name"
    )

    contact: str = Field(
        description="Customer's contact number"
    )

    pet_name: str = Field(
        description="Name of the pet"
    )

    pet_type: Literal["dog", "cat"] = Field(
        description="Pet type: dog or cat only"
    )

    breed: str = Field(
        description="Breed of the pet"
    )

    pet_age: str = Field(
        description="Age of the pet"
    )

    pet_size: str = Field(
        description="Size: small, medium or large"
    )

    fur_type: str = Field(
        description="Fur type: short, medium or long"
    )

    service: Literal[
        "Bath and Blow Dry",
        "Basic Grooming with Bath",
        "Basic Grooming without Bath",
        "Full Grooming",
        "Full Body Trim",
        "Home Grooming"
    ] = Field(
        description="Selected Pet Zone spa service"
    )

    date: str = Field(
        description="Preferred appointment date"
    )

    time: str = Field(
        description="Preferred appointment time"
    )


# ---------------------------------------
# 2. Shared state
# ---------------------------------------

class PetZoneState(TypedDict, total=False):

    message: str
    booking: dict
    approved: bool
    reply: str


# ---------------------------------------
# 3. Structured output
# ---------------------------------------

extractor = llm.with_structured_output(PetBooking)


# ---------------------------------------
# 4. Sales and Support node
# ---------------------------------------

def sales(state: PetZoneState) -> dict:

    prompt = f"""
    You are the Sales and Support assistant of Pet Zone.

    Extract the spa booking details from the customer's message.

    Only accept spa bookings for dogs and cats.

    Do not invent missing customer or pet information.
    If any required information is missing, extraction
    should fail rather than guessing.

    Customer message:
    {state['message']}
    """

    booking = extractor.invoke(prompt)

    return {
        "booking": booking.model_dump()
    }


# ---------------------------------------
# 5. Owner approval node
# ---------------------------------------

def owner_approval(state: PetZoneState) -> dict:

    decision = interrupt({
        "question": "Approve this Pet Zone spa booking?",
        "booking": state["booking"]
    })

    approved = (
        str(decision).strip().lower()
        in ("yes", "y")
    )

    return {
        "approved": approved
    }


# ---------------------------------------
# 6. Operations node
# ---------------------------------------

def operations(state: PetZoneState) -> dict:

    booking = state["booking"]

    save_booking(booking)

    return {
        "reply": (
            f"Your spa appointment is confirmed, "
            f"{booking['customer_name']}!\n"
            f"Pet: {booking['pet_name']}\n"
            f"Service: {booking['service']}\n"
            f"Date: {booking['date']}\n"
            f"Time: {booking['time']}\n"
            f"Thank you for choosing Pet Zone!"
        )
    }


# ---------------------------------------
# 7. Decline node
# ---------------------------------------

def decline(state: PetZoneState) -> dict:

    return {
        "reply": (
            "Sorry, we cannot confirm this "
            "appointment at the moment. "
            "Please contact Pet Zone for assistance."
        )
    }


# ---------------------------------------
# 8. Conditional routing
# ---------------------------------------

def after_approval(state: PetZoneState) -> str:

    return (
        "operations"
        if state["approved"]
        else "decline"
    )


# ---------------------------------------
# 9. Build the graph
# ---------------------------------------

builder = StateGraph(PetZoneState)

builder.add_node("sales", sales)
builder.add_node("owner_approval", owner_approval)
builder.add_node("operations", operations)
builder.add_node("decline", decline)

# Normal edges

builder.add_edge(START, "sales")

builder.add_edge("sales", "owner_approval")

# Conditional edge

builder.add_conditional_edges(
    "owner_approval",
    after_approval,
    {
        "operations": "operations",
        "decline": "decline"
    }
)

builder.add_edge("operations", END)
builder.add_edge("decline", END)


# ---------------------------------------
# 10. Compile with checkpointer
# ---------------------------------------

checkpointer = InMemorySaver()

graph = builder.compile(
    checkpointer=checkpointer
)
