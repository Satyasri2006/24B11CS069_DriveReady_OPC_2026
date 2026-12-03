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

!pip install -q langgraph

from typing import Literal
from typing_extensions import TypedDict
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END
from langchain_core.output_parsers import PydanticOutputParser

class BookshopState(TypedDict):
    message: str
    intent: str
    reply: str

class Intent(BaseModel):
    intent: Literal["order", "faq", "other"] = Field(
        description="order = customer wants to buy or place books order ;"
                    "faq = asks about prices, timings or policies; "
                    "other = greetings or anything unrelated to Bookshop"
    )

# Configure a Pydantic Output Parser to get formatting instructions
parser = PydanticOutputParser(pydantic_object=Intent)
instructions = parser.get_format_instructions()

FAQ_PROMPT = """You answer questions for The Rabbit Hole Bookshop.
Use get_price for prices, is_open for timings and search_faq for policies. Never guess.
If the answer isn't found, say "I'll check with the owner." Under 60 words."""

ORDER_PROMPT = """You take book orders for The Rabbit Hole Bookshop.
Use get_price for totals. Before log_order, make sure you have name, item, quantity and
pickup date; ask for anything missing. After saving, read the order back. Under 60 words."""

faq_agent = create_agent(model=llm, tools=[search_faq, get_price, is_open], system_prompt=FAQ_PROMPT)
order_agent = create_agent(model=llm, tools=[get_price, log_order], system_prompt=ORDER_PROMPT)

def classify(state: BookshopState) -> dict:
    # Construct the prompt safely without causing KeyError nested brackets issues
    prompt = (
        f"You are an intent classifier. Categorize the user message into one of: 'order', 'faq', 'other'.\n"
        f"{instructions}\n\n"
        f"User message: {state['message']}"
    )
    response = llm.invoke(prompt)
    try:
        parsed = parser.parse(response.content)
        return {"intent": parsed.intent}
    except Exception:
        # Fallback
        return {"intent": "other"}

def ask_agent(agent, message: str) -> str:
    result = agent.invoke({"messages": [{"role": "user", "content": message}]})
    return result["messages"][-1].content

def answer_faq(state: BookshopState) -> dict:
    return {"reply": ask_agent(faq_agent, state["message"])}

def take_order(state: BookshopState) -> dict:
    return {"reply": ask_agent(order_agent, state["message"])}

def other(state: BookshopState) -> dict:
    return {"reply": "Hello from The Rabbit Hole Bookshop! I can help with books, prices, orders and our policies."}

def route(state: BookshopState) -> str:
    return state["intent"]

builder = StateGraph(BookshopState)
builder.add_node("classify", classify)
builder.add_node("faq", answer_faq)
builder.add_node("order", take_order)
builder.add_node("other", other)
builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", route, {"order": "order", "faq": "faq", "other": "other"})
builder.add_edge("faq", END)
builder.add_edge("order", END)
builder.add_edge("other", END)
graph = builder.compile()

from IPython.display import Image, display
display(Image(graph.get_graph().draw_mermaid_png()))

tests = ["Do you deliver to my area?",
         "I'm Ravi, book 2 Before The Coffee Gets Cold by Toshikazu Kawaguchi books for 24 Dec",
         "Good morning!",
         "Is the gift wrapping available?"]

for msg in tests:
    print("\nCustomer:", msg)
    for step in graph.stream({"message": msg}, stream_mode="updates"):
        print("  ", step)
