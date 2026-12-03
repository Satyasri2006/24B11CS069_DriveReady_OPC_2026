
import csv
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from .env
load_dotenv()

# Initialize the LLM
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    max_retries=3
)

# Pet Zone spa services
SPA_SERVICES = [
    "Bath and Blow Dry",
    "Basic Grooming with Bath",
    "Basic Grooming without Bath",
    "Full Grooming",
    "Full Body Trim",
    "Home Grooming"
]


# Function to save an approved booking
def save_booking(
    booking: dict,
    path: str = "data/spa_bookings.csv"
) -> None:

    os.makedirs("data", exist_ok=True)

    is_new = not os.path.exists(path)

    fields = [
        "customer_name",
        "contact",
        "pet_name",
        "pet_type",
        "breed",
        "pet_age",
        "pet_size",
        "fur_type",
        "service",
        "date",
        "time"
    ]

    with open(path, "a", newline="", encoding="utf-8") as f:

        writer = csv.DictWriter(
            f,
            fieldnames=fields
        )

        if is_new:
            writer.writeheader()

        writer.writerow({
            key: booking[key] for key in fields
        })
