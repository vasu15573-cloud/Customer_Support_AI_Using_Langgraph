# AI-Powered Customer Support Automation System using LangGraph

## Project Overview

This project implements an AI-powered Customer Support Automation System using LangGraph.

The system automates customer support operations by:

- Identifying customer intent
- Routing queries to the appropriate department
- Retrieving information from company documents using RAG
- Maintaining customer conversation history using SQLite
- Supporting Human-in-the-Loop approval workflows
- Generating professional customer responses

---

## Business Problem

ABC Technologies receives a large number of customer support requests related to:

- Product information
- Technical issues
- Billing queries
- Account management

Manual handling of these requests results in:

- Increased response time
- Higher operational costs
- Reduced customer satisfaction

The goal is to automate support operations while maintaining human oversight for sensitive actions.

---

## Features

### Intent Classification

Customer queries are classified into:

- Sales
- Technical Support
- Billing
- Account Management
- Memory Recall

---

### Department Routing

Queries are automatically routed to specialized agents.

| Department | Handles |
|------------|----------|
| Sales | Pricing, subscriptions, plans |
| Technical Support | Errors, crashes, installation issues |
| Billing | Payments, invoices, refunds |
| Account | Password reset, profile management |

---

### Retrieval-Augmented Generation (RAG)

The system retrieves information from company documents:

- Company Policy Document
- Pricing Guide
- Technical Manual
- FAQ Document

Technologies:

- ChromaDB
- HuggingFace Embeddings
- Sentence Transformers

---

### SQLite Memory

The system stores previous customer interactions.

Example:

Customer:

I forgot my password.

Later:

What was my previous support issue?

The system retrieves the previous interaction from SQLite memory.

---

### Human-in-the-Loop Approval

The following requests require supervisor approval:

- Refund requests
- Subscription cancellation
- Account closure
- Compensation requests
- Escalation to management

---

### Supervisor Agent

The supervisor agent:

- Reviews generated responses
- Improves response quality
- Creates final customer-facing responses

---

## Project Architecture

Customer Query

↓

Intent Classification

↓

Department Routing

↓

Department Agent

↓

RAG Retrieval

↓

Human Approval (if required)

↓

Supervisor Agent

↓

SQLite Memory

↓

Final Response

---

## Project Structure

```text
customer_support_ai/

│
├── app.py
├── graph.py
├── state.py
├── classifier.py
├── memory.py
├── rag.py
├── build_rag.py
├── approval.py
├── supervisor.py
│
├── customer_memory.db
│
├── Docs/
│   ├── company_policy.txt
│   ├── pricing_guide.txt
│   ├── technical_manual.txt
│   └── faq.txt
│
└── agents/
    ├── sales_agent.py
    ├── technical_agent.py
    ├── billing_agent.py
    └── account_agent.py
```

---

## Technologies Used

- Python
- LangGraph
- LangChain
- ChromaDB
- SQLite
- HuggingFace Embeddings
- Sentence Transformers

---

## Installation

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```bash
pip install langgraph
pip install langchain
pip install langchain-community
pip install langchain-text-splitters
pip install langchain-huggingface
pip install langchain-chroma
pip install chromadb
pip install sentence-transformers
```

---

## Build Vector Database

```bash
python build_rag.py
```

Expected Output:

```text
Vector Store Created Successfully
```

---

## Run Application

```bash
python app.py
```

---

## Demonstration Queries

### Query 1

What are the pricing plans available for your software?

Expected Route:

Sales Agent

---

### Query 2

I forgot my account password.

Expected Route:

Account Agent

---

### Query 3

My application crashes whenever I upload a file.

Expected Route:

Technical Support Agent

---

### Query 4

I need a refund for my annual subscription.

Expected Route:

Billing Agent → Human Approval

---

### Query 5

What was my previous support issue?

Expected Route:

SQLite Memory Recall

---

## Assignment Tasks Completed

| Task | Status |
|--------|---------|
| Workflow Design | Completed |
| State Structure | Completed |
| Intent Classification | Completed |
| Conditional Routing | Completed |
| Specialized Agents | Completed |
| RAG Integration | Completed |
| SQLite Memory | Completed |
| Human-in-the-Loop | Completed |
| Supervisor Agent | Completed |
| Demonstration | Completed |

---

## Author

Developed as part of the Agentic AI / LangGraph Customer Support Automation Project.