import json, functools
from openai import RateLimitError, APIConnectionError

MODEL = "openai/gpt-oss-20b"
ARCHIVE = {"the midnight library by matt haig": 399, "before the coffee gets cold by toshikazu kawaguchi": 350, "the silent patient by alex michaelides": 450}

SYSTEM = f"""ROLE:   You are the friendly assistant for The Rabbit Hole Bookshop.
FACTS:  Books with prices in rupees: {json.dumps(ARCHIVE)}
        The working hours are 8 AM to 10 PM. The Bookshop remains closed on Wednesday. Payment methods are cash and UPI. Gift wrapping is available. Delivery is available. We sell classics, fiction, fantasy, mystery, romance, thriller, science fiction and non-fiction books.
RULES:  Never invent book details, prices or availability. Never promise a delivery time. If it isn't in FACTS, say "I'll check with the owner." Remember the customer's name and order during the chat.
FORMAT: Under 50 words, friendly, English or Telugu matching the customer."""

def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        print(f"   [log] {func.__name__}{args} -> {result!r}")
        return result
    return wrapper

@log_call
def get_price(item: str, qty: int = 1) -> int:
    """Return the total price in rupees for qty of an item in the archive."""
    return ARCHIVE[item.lower().strip()] * qty

history = [{"role": "system", "content": SYSTEM}]
MAX_TURNS = 8

def chat(user_text: str) -> str:
    history.append({"role": "user", "content": user_text})
    recent = [history[0]] + history[1:][-MAX_TURNS:]
    try:
        response = client.chat.completions.create(model=MODEL, messages=recent, temperature=0.3)
        reply = response.choices[0].message.content
    except RateLimitError:
        reply = "We're a little busy. Please try again in a minute."
    except APIConnectionError:
        reply = "I can't reach the server right now. Please try again shortly."
    history.append({"role": "assistant", "content": reply})
    return reply

print("Total for 3 'Before the Coffee Gets Cold':", get_price("Before the Coffee Gets Cold by Toshikazu Kawaguchi", 3))
while True:
    text = input("You: ")
    if text.lower().strip() in ("bye", "exit", "quit"):
        print("Bot: Thank you for visiting The Rabbit Hole Bookshop!")
        break
    print("Bot:", chat(text))
