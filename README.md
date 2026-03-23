# Internal Knowledge Assistant (RAG + FastAPI + ChromaDB + n8n)

An internal AI knowledge assistant that answers questions from enterprise-style documents using a Retrieval-Augmented Generation (RAG) pipeline. The project combines Python-based document ingestion, vector search with ChromaDB, FastAPI for serving the AI backend, and n8n for webhook-based workflow orchestration.

## Project Overview

This project simulates an internal enterprise assistant that helps users query policy and process documents such as HR leave policy, onboarding guides, and procurement SOPs.

Example questions:
- How many annual leaves are allowed?
- What is the onboarding process?
- Who approves procurement above 20,000 AED?

The system retrieves relevant document chunks from a vector database and generates grounded answers with source references.

## Architecture

Documents  
→ Python ingestion pipeline  
→ Chunking + embeddings  
→ ChromaDB vector database  
→ FastAPI `/ask` endpoint  
→ n8n Webhook → HTTP Request → Respond to Webhook  
→ User receives grounded answer with sources

## Tech Stack

- Python
- FastAPI
- OpenAI API
- ChromaDB
- n8n
- PowerShell / VS Code
- Webhooks

## Features

- Document ingestion from local files
- Text chunking for retrieval
- Embedding generation
- Vector search using ChromaDB
- Retrieval-Augmented Generation (RAG)
- FastAPI endpoint for query handling
- n8n workflow integration using webhooks
- Source-based responses

## Project Structure

```text
internal-knowledge-assistant-rag-n8n/
│
├── app/
│   └── api.py
│
├── scripts/
│   ├── load_docs.py
│   ├── chunk_docs.py
│   ├── ingest_to_chroma.py
│   └── query_rag.py
│
├── data/
│   └── sample_docs/
│       ├── HR_Leave_Policy.txt
│       ├── Onboarding_Process.txt
│       └── Procurement_SOP.txt
│
├── db/
├── docs/
├── logs/
├── workflows/
├── .gitignore
├── requirements.txt
└── README.md
