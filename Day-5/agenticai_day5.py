!pip install -q langchain langchain-groq gspread

import os
from google.colab import userdata, auth
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")

from langchain_groq import ChatGroq
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.2, max_retries=3)

auth.authenticate_user()
import gspread
from google.auth import default
creds, _ = default()
gc = gspread.authorize(creds)
sh = gc.create("The Rabbit Hole Bookshop Orders")      # run once; next time use gc.open("The Rabbit Hole Bookshop Orders")
ws = sh.sheet1
ws.append_row(["name", "item", "qty", "date", "gift_wrapping", "total"])
print("Sheet ready:", sh.url)

from typing import Literal
from pydantic import BaseModel, Field
from langchain.tools import tool

ARCHIVE = {"the midnight library by matt haig": 399, "before the coffee gets cold by toshikazu kawaguchi": 350, "the silent patient by alex michaelides": 450}
HOURS = {"monday": "9 am to 8 pm", "tuesday": "9 am to 8 pm", "wednesday": "9 am to 8 pm",
         "thursday": "9 am to 8 pm", "friday": "9 am to 8 pm", "saturday": "9 am to 8 pm",
         "sunday": "10 am to 6 pm"}

class Order(BaseModel):
    """A books order taken from a customer's chat message."""
    name: str = Field(description="Customer's first name")
    item: Literal["the midnight library by matt haig", "before the coffee gets cold by toshikazu kawaguchi", "the silent patient by alex michaelides"] = Field(description="Menu item")
    qty: int = Field(description="How many", ge=1)
    date: str = Field(description="Pickup date as the customer said it")
    gift_wrapping: bool = Field(description="True if the customer asked for gift wrapping")

@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get the total price in rupees for a quantity of one book item.

    Args:
        item: Archive item, e.g. "the midnight library by matt haig", "before the coffee gets cold by toshikazu kawaguchi" or "the silent patient by alex michaelides"
        qty: How many the customer wants
    """
    price = ARCHIVE.get(item.lower().strip())
    if price is None:
        return f"'{item}' is not in the archive. We have: {', '.join(ARCHIVE)}."
    return f"{qty} x {item} = Rs {price * qty}"

@tool
def is_open(day: str) -> str:
    """Check the bookshop's opening hours for a day of the week, e.g. "sunday"."""
    hours = HOURS.get(day.lower().strip())
    return f"Open {hours} on {day}." if hours else f"'{day}' is not a day of the week."

@tool
def log_order(name: str, item: str, qty: int, date: str, gift_wrapping: bool) -> str:
    """Save a confirmed book order to the Orders sheet.
    Use only when the customer has given their name, item, quantity and pickup date."""
    try:
        order = Order(name=name, item=item.lower().strip(), qty=qty, date=date, gift_wrapping=gift_wrapping)
    except Exception as e:
        return f"Could not save the order: {e}. Ask the customer to correct it."
    total = ARCHIVE[order.item] * order.qty
    ws.append_row([order.name, order.item, order.qty, order.date,
                   "yes" if order.gift_wrapping else "no", total])
    return f"Saved: {order.qty} x {order.item} for {order.name} on {order.date}, Rs {total}."

from langchain.agents import create_agent

SYSTEM = """ROLE:   You are the friendly order assistant for The Rabbit Hole Bookshop.
FACTS:  Orders need 24 hours' notice. Gift wrapping is available.
RULES:  Always use get_price for prices and is_open for timings; never guess them.
        Before log_order, make sure you have name, item, quantity and pickup date; ask if missing.
        After saving, read the order back with the total.
FORMAT: Under 60 words, friendly, English or Telugu matching the customer."""

agent = create_agent(model=llm, tools=[get_price, is_open, log_order], system_prompt=SYSTEM)

history = []
def chat(text: str) -> str:
    global history
    try:
        result = agent.invoke({"messages": history + [{"role": "user", "content": text}]})
        history = result["messages"]                  # keep the whole run as memory
        return history[-1].content
    except Exception as e:
        print("Agent error:", e)
        return "Sorry, I'm a little busy. Please try again in a minute."

print(chat("Are you open on Sunday? How much are 2 Midnight Library books by Matt Haig?"))
print(chat("I'm Ravi. Please book 2 Midnight Library by Matt Haig books for 24 Dec with gift wrapping please."))   # check your sheet!

!pip install -q chromadb
import chromadb

FAQS = {
    "delivery":     "We deliver within 5 km of the bookshop. Delivery is Rs 50, free for orders above Rs 2,000.",
    "payment":      "We accept UPI and cash. Orders above Rs 1,000 need a 50% advance by UPI.",
    "cancellation": "Cancellation is free up to 12 hours before pickup. After that, the advance is not refunded.",
    "gift-wrapping":      "All our books have gift wrapping available which costs Rs 60 extra.",
    "message":      "A message on the gift-wrapping is free, up to 20 letters.",
    "discounts":    "Bulk-order discounts need the owner's approval.",
    "pickup":       "Pickup is during opening hours: Monday to Saturday 9 am to 8 pm, Sunday 10 am to 6 pm.",
}

client = chromadb.Client()
faq = client.get_or_create_collection(name="rabbit_hole_bookshop_faq")
faq.upsert(ids=list(FAQS.keys()), documents=list(FAQS.values()))   # upsert = add or update
print(faq.count(), "facts stored")
print(faq.query(query_texts=["Can you send the books to my house?"], n_results=2)["documents"][0])

@tool
def search_faq(question: str) -> str:
    """Search The Rabbit Hole Bookshop's policies and FAQs: delivery, payment, cancellation, gift-wrapping, message, discounts, and pickup.
    Use for any question about rules or policies, not for prices or opening hours."""
    results = faq.query(query_texts=[question], n_results=3)
    return "\n".join(results["documents"][0])

from langgraph.checkpoint.memory import InMemorySaver
from langchain.agents import create_agent

SYSTEM = """ROLE:   You are the friendly assistant for The Rabbit Hole Bookshop.
RULES:  Use get_price for prices and is_open for timings; never guess them.
        For any policy question, use search_faq and answer ONLY from what it returns.
        If the answer isn't there, say "I'll check with the owner."
        Before log_order, make sure you have name, item, quantity and pickup date; ask if missing.
FORMAT: Under 60 words, friendly, English or Telugu matching the customer."""

agent = create_agent(model=llm, tools=[get_price, is_open, log_order, search_faq],
                     system_prompt=SYSTEM, checkpointer=InMemorySaver())

def chat(thread_id: str, text: str) -> str:
    config = {"configurable": {"thread_id": thread_id}}
    try:
        result = agent.invoke({"messages": [{"role": "user", "content": text}]}, config)
        return result["messages"][-1].content
    except Exception as e:
        print("Agent error:", e)
        return "Sorry, I'm a little busy. Please try again in a minute."

print(chat("ravi", "Hi, I'm Ravi. Do you deliver? My order is about Rs 1,300."))
print(chat("ravi", "Can I have a custom message on the book's gift wrapping?"))
print(chat("sravani", "Can I cancel tomorrow morning if I pick up tomorrow evening?"))
print(chat("ravi", "What's my name, and will I pay for delivery?"))   # memory + RAG together
