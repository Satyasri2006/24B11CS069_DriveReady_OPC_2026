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

The system instructions ensure that policy-related responses are based on retrieved information. If the required information is unavailable, the
