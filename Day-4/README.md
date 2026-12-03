# Day 4 – Building a Tool-Calling AI Agent with LangChain

## Overview

Day 4 focused on developing an AI agent that can interact with external tools to perform practical tasks. Instead of simply generating text responses, the agent can invoke predefined Python functions, retrieve information and perform actions based on customer requests.

For this implementation, I developed an order-assistance system for **The Rabbit Hole Bookshop**, integrating LangChain, the Groq LLM and Google Sheets.

## Concepts Learned

- Understanding tool calling and how AI agents interact with external functions.
- Creating custom tools using LangChain's `@tool` decorator.
- Defining tool descriptions and parameters to guide tool selection.
- Using `create_agent()` to build an agent with multiple tools.
- Integrating Groq's LLM using `ChatGroq`.
- Using Pydantic models for structured data validation.
- Implementing input validation with `BaseModel`, `Field` and `Literal`.
- Connecting Python applications with Google Sheets using `gspread`.
- Maintaining conversational context using chat history.
- Handling errors during agent execution and tool
