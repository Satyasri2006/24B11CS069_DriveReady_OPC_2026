# Day 6 – Intent-Based Routing Using LangGraph

## Overview

Day 6 focused on building structured AI workflows using LangGraph. I explored how user messages can be classified based on their intent and directed to different processing paths.

This approach helps organize an AI assistant by separating different types of requests instead of handling every query through the same workflow.

## Concepts Learned

- Introduction to LangGraph and graph-based workflows.
- Understanding StateGraph and shared state.
- Creating nodes for individual processing tasks.
- Defining edges between nodes.
- Implementing conditional edges.
- Understanding intent classification.
- Creating routing functions.
- Compiling and executing a graph.
- Managing different paths based on user input.

## Mini Project – The Rabbit Hole Bookshop Assistant

Explored intent-based routing to organize customer interactions within the Rabbit Hole Bookshop assistant.

Customer queries can be categorized into different types:

- **Book Enquiries:** Questions about books, authors, genres and availability.
- **Recommendations:** Requests for suggestions based on interests and budgets.
- **General Queries:** Greetings, store-related questions and other conversations.

Based on the identified intent, the workflow can direct the query to the appropriate handling path.

## Technologies Used

- Python
- LangGraph
- LangChain
- LLM API
- StateGraph
- Conditional Routing

## Outcome

Learned how to create graph-based conversational workflows and use intent classification and conditional routing to organize the behaviour of an AI assistant.
