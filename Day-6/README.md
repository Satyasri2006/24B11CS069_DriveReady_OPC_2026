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

### 2. Implement
