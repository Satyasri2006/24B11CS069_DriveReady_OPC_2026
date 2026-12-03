# Day 5 – Implementing RAG and Conversational Memory

## Overview

Day 5 focused on implementing Retrieval-Augmented Generation (RAG) to help an AI assistant retrieve relevant information from a predefined knowledge base before generating responses.

Building on the Day-4 bookshop ordering agent, I integrated ChromaDB to store and retrieve frequently asked questions and store policies. I also explored LangGraph checkpointing to maintain conversational context across multiple interactions.

## Concepts Learned

- Understanding Retrieval-Augmented Generation (RAG).
- Creating and managing collections in ChromaDB.
- Storing documents using unique IDs.
- Using `upsert()` to add or update knowledge-base entries.
- Performing semantic search using vector similarity.
- Retrieving relevant documents based on user queries.
- Creating custom retrieval tools using LangChain's `@tool` decorator.
- Integrating RAG into an existing AI agent.
- Understanding conversational state and memory.
- Using LangGraph's `InMemorySaver` for checkpointing.
- Managing conversations using `thread_id`.

## Project – The Rabbit Hole Bookshop Assistant

Enhanced the existing Rabbit Hole Bookshop assistant by introducing a retrieval-based FAQ system.

### 1. Creating the Knowledge Base

Created a predefined FAQ collection containing information about:

- Delivery charges and delivery coverage.
- Accepted payment methods and advance payments.
- Order cancellation policies.
- Gift-wrapping charges.
- Custom gift messages.
- Bulk-order discounts.
- Book pickup timings.

These FAQs are stored in a ChromaDB collection named `rabbit_hole_bookshop_faq`.

### 2. Implementing Semantic Search

Created a custom tool called `search_faq()` that accepts a customer's question and retrieves the three most relevant FAQ entries from ChromaDB.

This allows the assistant to identify relevant policies even when customers phrase their questions differently from the stored FAQ descriptions.

### 3. Integrating RAG with the AI Agent

Integrated the FAQ retrieval tool with the existing bookshop agent alongside the previous tools:

- `get_price()` – Retrieves book prices and calculates order totals.
- `is_open()` – Checks bookshop opening hours.
- `log_order()` – Validates and records customer orders.
- `search_faq()` – Retrieves relevant information from the FAQ knowledge base.

The system instructions ensure that policy-related responses are based on retrieved information. If the required information is unavailable, the assistant responds with "I'll check with the owner."

### 4. Adding Conversational Memory

Introduced LangGraph's `InMemorySaver` as a checkpointer to preserve conversation state.

Used `thread_id` to maintain separate conversations for different customers. This allows the assistant to remember previously shared information and use it when responding to follow-up questions.

## Technologies and Libraries Used

- Python
- LangChain
- LangChain Groq
- LangGraph
- ChromaDB
- Pydantic
- Google Colab
- Google Sheets
- `gspread`
- `InMemorySaver`

## Workflow

1. A customer submits a question to the bookshop assistant.
2. The LLM identifies the type of request.
3. For policy-related questions, the agent invokes `search_faq()`.
4. ChromaDB performs semantic retrieval and returns relevant FAQ entries.
5. The LLM uses the retrieved information to formulate a response.
6. The checkpointer maintains conversation state using the customer's `thread_id`.
7. The assistant uses previous interactions when answering follow-up questions.

## Example Interactions

**Example 1 – Delivery Enquiry**

Customer: "Do you deliver? My order is about ₹1,300."

The assistant retrieves the delivery policy and uses it to explain the delivery charges and applicable conditions.

**Example 2 – Gift Message**

Customer: "Can I have a custom message on the book's gift wrapping?"

The assistant retrieves the gift-message policy and explains the available option.

**Example 3 – Cancellation Enquiry**

Customer: "Can I cancel tomorrow morning if I pick up tomorrow evening?"

The assistant retrieves the cancellation policy and explains the applicable conditions.

**Example 4 – Conversational Memory**

Customer: "What's my name, and will I pay for delivery?"

The assistant uses the previous conversation associated with the same `thread_id` to recall the customer's name and retrieve the relevant delivery information.

## Outcome

Successfully extended the Rabbit Hole Bookshop assistant with a ChromaDB-powered FAQ retrieval system and conversational checkpointing.

This exercise demonstrated how RAG can provide more contextually relevant and knowledge-grounded responses, while LangGraph checkpointing helps maintain conversation state across multiple interactions.
