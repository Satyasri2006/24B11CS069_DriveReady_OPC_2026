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
- Handling errors during agent execution and tool operations.

## Project – The Rabbit Hole Bookshop Order Assistant

Developed an AI-powered ordering assistant that helps customers enquire about books and place orders through natural language conversations.

The agent uses three custom tools to perform different operations:

### 1. get_price()

- Retrieves the price of a book from the predefined book archive.
- Calculates the total cost based on the requested quantity.
- Handles requests for books that are not available in the archive.

### 2. is_open()

- Checks the bookshop's opening hours for a specified day.
- Retrieves timings from a predefined weekly schedule.
- Avoids generating incorrect or unsupported opening-hour information.

### 3. log_order()

- Collects and validates customer order details.
- Uses a Pydantic model to validate the customer's name, book, quantity, pickup date and gift-wrapping preference.
- Calculates the order total.
- Saves confirmed order details to Google Sheets.

## Bookshop Information

The assistant works with a predefined book archive:

| Book | Price |
|---|---:|
| The Midnight Library – Matt Haig | ₹399 |
| Before the Coffee Gets Cold – Toshikazu Kawaguchi | ₹350 |
| The Silent Patient – Alex Michaelides | ₹450 |

**Store policies:**
- Orders require 24 hours' advance notice.
- Gift wrapping is available.
- Opening hours are maintained separately for each day of the week.

## Workflow

1. The customer sends a message to the AI assistant.
2. The Groq-powered LLM interprets the request.
3. The agent selects the appropriate tool based on the customer's query.
4. The selected tool executes the required operation.
5. For order placement, customer details are validated using Pydantic.
6. The confirmed order is recorded in Google Sheets.
7. The assistant communicates the result to the customer.

## Technologies and Libraries Used

- Python
- LangChain
- LangChain Groq
- Groq – `openai/gpt-oss-20b`
- Google Colab
- Google Sheets API
- `gspread`
- Pydantic

## Outcome

Successfully developed a tool-enabled AI agent capable of handling bookshop enquiries, checking prices and opening hours, and recording customer orders in Google Sheets.

This exercise demonstrated how LLMs can be connected to external tools and services to perform real-world tasks beyond ordinary text generation.
