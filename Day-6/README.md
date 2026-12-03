# Day 6 – Intent-Based Routing with LangGraph

## Overview

Day 6 focused on building structured AI workflows using LangGraph. The objective was to classify customer messages based on their intent and route them to the appropriate processing agent.

For this exercise, I extended The Rabbit Hole Bookshop assistant by implementing an intent-classification system with separate agents for handling customer orders and frequently asked questions.

## Concepts Learned

- Understanding LangGraph and graph-based workflows.
- Creating structured application state using `TypedDict`.
- Defining workflow nodes using `StateGraph`.
- Understanding START and END nodes.
- Implementing intent classification using an LLM.
- Using Pydantic models with `Literal` to define structured outputs.
- Working with `PydanticOutputParser` to parse model responses.
- Implementing conditional edges for dynamic routing.
- Creating specialized agents for different tasks.
- Visualizing workflows using Mermaid diagrams.
- Streaming graph execution updates using `graph.stream()`.

## Project – The Rabbit Hole Bookshop Assistant

Developed an intent-based routing system that directs customer messages to different processing paths depending on their purpose.

### 1. Defining the Workflow State

Created a `BookshopState` using `TypedDict` with three keys:

- `message` – Stores the customer's input.
- `intent` – Stores the classified intent.
- `reply` – Stores the generated response.

### 2. Implementing Intent Classification

Created an `Intent` Pydantic model to restrict classification results to three predefined categories:

- **order:** Customers who want to purchase or place a book order.
- **faq:** Questions about book prices, opening hours or store policies.
- **other:** Greetings and messages unrelated to bookshop services.

Used `PydanticOutputParser` to provide formatting instructions and parse the LLM's response into a structured output.

A fallback mechanism assigns the `other` intent if parsing fails.

### 3. Creating Specialized Agents

Implemented two separate agents using LangChain's `create_agent()`:

**FAQ Agent**
- Handles customer questions about bookshop policies.
- Uses `search_faq()` to retrieve information from ChromaDB.
- Uses `get_price()` for book prices.
- Uses `is_open()` for opening hours.

**Order Agent**
- Handles customer book-order requests.
- Uses `get_price()` to calculate order totals.
- Uses `log_order()` to validate and save orders to Google Sheets.
- Requests missing order details before proceeding.

### 4. Building the LangGraph Workflow

Created a graph using `StateGraph` with four nodes:

| Node | Responsibility |
|---|---|
| `classify` | Identifies the customer's intent. |
| `faq` | Processes frequently asked questions. |
| `order` | Handles book-order requests. |
| `other` | Responds to greetings and unrelated messages. |

The workflow begins at the `classify` node. Based on the identified intent, a conditional edge routes the message to the appropriate node.

Each processing node generates a response and connects to the END node.

### 5. Workflow Visualization and Testing

Used Mermaid graph visualization to display the workflow structure.

Tested the graph using different customer messages and `graph.stream()` to observe the updates generated during execution.

## Workflow

1. Customer submits a message.
2. The `classify` node sends the message to the LLM for intent identification.
3. The response is parsed into a structured intent category.
4. A conditional edge determines the next processing node.
5. The FAQ agent, order agent or general response node handles the request.
6. The generated response is stored in the `reply` state.
7. The workflow reaches the END node.

## Technologies and Libraries Used

- Python
- LangChain
- LangChain Groq
- LangGraph
- Pydantic
- ChromaDB
- Google Sheets
- `gspread`
- `TypedDict`
- `PydanticOutputParser`
- Mermaid

## Outcome

Successfully developed an intent-based routing workflow for The Rabbit Hole Bookshop using LangGraph.

The implementation demonstrates how customer requests can be classified and directed to specialized agents through conditional edges, making the assistant's workflow more organized and modular.
