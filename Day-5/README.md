# Day 5 – RAG, Embeddings and Vector Databases

## Overview

Day 5 introduced Retrieval-Augmented Generation (RAG), a technique that allows an AI assistant to retrieve relevant information from an external knowledge source before generating a response.

I explored how documents can be divided into smaller chunks, converted into embeddings and stored in a vector database for semantic retrieval.

## Concepts Learned

- Understanding Retrieval-Augmented Generation (RAG).
- Splitting documents into smaller chunks.
- Understanding text embeddings and semantic similarity.
- Exploring vector databases.
- Storing and retrieving information using ChromaDB.
- Understanding how retrieved context improves LLM responses.
- Combining retrieval tools with an AI agent.
- Exploring conversation state and memory using LangGraph.

## Mini Project – The Rabbit Hole Bookshop Assistant

Explored the use of RAG to provide the Rabbit Hole Bookshop assistant with access to a structured knowledge base.

The knowledge base can contain information about book categories, descriptions, store policies, reservations and other customer-related information.

Instead of depending only on the model's general knowledge, the assistant can retrieve relevant information to generate more grounded responses.

## Technologies Used

- Python
- LangChain
- LangGraph
- ChromaDB
- Embeddings
- Vector Search
- RAG

## Outcome

Understood how RAG combines information retrieval with language generation and how vector databases help an AI assistant find relevant information from a knowledge base.
