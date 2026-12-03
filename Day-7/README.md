# Day 7 – Introduction to LangGraph and Human-in-the-Loop Workflows

## Overview

Day 7 focused on LangGraph and its role in building stateful, multi-step AI workflows. I explored how graph-based execution, shared state and conditional transitions can be used to manage application logic. I also learned how human input can be incorporated into an AI workflow before completing important actions.

## Concepts Learned

- Introduction to LangGraph and graph-based workflows.
- Understanding graph state using `TypedDict`.
- Creating workflow nodes and defining their responsibilities.
- Connecting nodes using edges and conditional transitions.
- Understanding the `START` and `END` nodes.
- Implementing human-in-the-loop workflows using `interrupt()`.
- Resuming paused workflows using `Command(resume=...)`.
- Using checkpointers to preserve workflow state.
- Managing workflow sessions using `thread_id`.
- Working with structured outputs using Pydantic models.

## Mini Project – Pet Zone Spa Booking Approval System

Developed a spa booking approval workflow for the Pet Zone application using LangGraph.

The workflow collects customer booking details, processes them through a Sales and Support node, and pauses at an Owner Approval node for human review. Based on the owner's decision, the workflow either proceeds to the Operations node to save the approved booking or moves to a Decline node.

The application uses a terminal-based interface to demonstrate how an owner can approve or reject a booking before it is stored.

## Technologies Used

- Python
- LangGraph
- LangChain
- Groq LLM
- Pydantic
- TypedDict
- CSV for booking storage
- InMemorySaver Checkpointer

## Outcome

Gained practical experience in building stateful workflows with LangGraph and implementing human-in-the-loop approval mechanisms. Understood how checkpoints, thread IDs and workflow resumption help manage processes that require human decisions before execution.
