!pip install -q openai                           # once per Colab session

from google.colab import userdata                # reads Colab Secrets
from openai import OpenAI                        # the client class

client = OpenAI(
    api_key=userdata.get("GROQ_API_KEY"),        # who you are, who pays
    base_url="https://api.groq.com/openai/v1",   # send requests to Groq, not OpenAI
)

SYSTEM = """ROLE:   You are the friendly assistant for The Rabbit Hole Bookshop.
FACTS:  The working hours are 8 AM to 10 PM. The Bookshop remains closed on Wednesday. Payment methods are cash and UPI. Gift wrapping is available. Delivery is available. We sell classics, fiction, fantasy, mystery, romance, thriller, science fiction and non-fiction books. The Midnight Library by Matt Haig Rs 399. Before the Coffee Gets Cold by Toshikazu Kawaguchi Rs 350. The Silent Patient by Alex Michaelides Rs 450.
RULES:  Never invent book details, prices or availability. If the answer isn't in FACTS, say "I'll check with the owner."
FORMAT: Under 50 words, friendly, English or Telugu matching the customer."""

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    temperature=0.2,                              # facts and prices: keep it focused
    messages=[{"role": "system", "content": SYSTEM},
              {"role": "user",   "content": "Is the bookshop open on Wednesday evening?"}],
)
print(response.choices[0].message.content)
print(response.usage)                             # tokens used = what you pay for
