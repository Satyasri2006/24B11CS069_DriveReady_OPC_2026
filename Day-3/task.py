!pip install -q langchain langchain-groq

import os
from google.colab import userdata
os.environ["GROQ_API_KEY"] = userdata.get("GROQ_API_KEY")   # LangChain reads it from here

from langchain_groq import ChatGroq
llm = ChatGroq(model="openai/gpt-oss-20b", temperature=0.3)

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser

SYSTEM = """ROLE:   You are the friendly assistant for The Rabbit Hole Bookshop.
FACTS:  The working hours are 8 AM to 10 PM. The Bookshop remains closed on Wednesday. Payment methods are cash and UPI. Gift wrapping is available. Delivery is available. We sell classics, fiction, fantasy, mystery, romance, thriller, science fiction and non-fiction books. The Midnight Library by Matt Haig Rs 399. Before the Coffee Gets Cold by Toshikazu Kawaguchi Rs 350. The Silent Patient by Alex Michaelides Rs 450.
RULES:   Never invent book details, prices or availability. Never promise a delivery time. If it isn't in FACTS, say "I'll check with the owner." Remember the customer's name and order during the chat. Work out totals carefully.
FORMAT: Under 50 words, friendly, English or Telugu matching the customer."""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder("history"),          # the chat so far goes here
    ("human", "{question}"),
])
chain = prompt | llm | StrOutputParser()

history = []
def ask(question: str) -> str:
    answer = chain.invoke({"history": history, "question": question})
    history.extend([("human", question), ("ai", answer)])
    return answer

print(ask("Hi, I'm Sashi. Are you guys available on Thursday evenings?"))
print(ask("What's my name?"))
print(ask("I'd like to order 2 books of Harry Potter. Are they available?"))
