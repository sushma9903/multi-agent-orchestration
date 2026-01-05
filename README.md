---

# 🧠 Multi-Agent AI System

*MCP Tooling + RAG + Manager–Worker Orchestration*

---

## 📌 Overview

This repository contains a **fully working, end-to-end multi-agent AI system** built incrementally from the ground up.

The system combines:

* **Live tool-based intelligence** using an MCP tool server
* **Grounded internal knowledge retrieval** using a RAG pipeline
* **Agent-to-agent orchestration** using a manager–router–worker architecture

Each component is designed, validated, and integrated with **clear separation of concerns**, making the system deterministic, explainable, and production-oriented.

---

## 🏗️ System Architecture

```
User Query
   ↓
Orchestrator
   ↓
Manager (Planner Agent)
   ↓
Structured Task Plan
   ↓
Router
   ↓
Worker Agents
   ├── Tool Worker (MCP-based live tools)
   └── RAG Worker (FAISS-based retrieval)
   ↓
Orchestrator (Result Aggregation)
   ↓
Final Response
```

---

## 📂 Project Structure

```
AI Tasks/
│
├── task1-mcp-server/
│   └── server/
│       └── main.py
│
├── task2-mcp+agent/
│   └── agent/
│       ├── agent.py
│       ├── worker.py
│       └── test_worker.py
│
├── task3-rag-system/
│   ├── rag_pipeline.py
│   ├── rag_agent.py
│   ├── rag_worker.py
│   ├── company_policies.md
│   └── test_rag_worker.py
│
└── multi-agent-orchestration/
    ├── orchestrator.py
    ├── manager.py
    ├── router.py
    ├── schemas.py
    ├── test_orchestrator.py
    ├── requirements.txt
    └── .env
```

Each folder represents a **standalone milestone** that was tested independently before being integrated into the final system.

---

## 🧩 Component Explanation

### 1️⃣ MCP Tool Server (`task1-mcp-server`)

**Purpose**
Provides a reusable, agent-agnostic tool infrastructure.

**What it does**

* Implements a Model Context Protocol (MCP) server over STDIO
* Exposes real-world tools:

  * Weather
  * Stock prices
  * Web search
* Defines strict JSON schemas and tool contracts
* Contains no agent or reasoning logic

This layer acts as a **clean service boundary** between tools and agents.

---

### 2️⃣ MCP + AI Agent (`task2-mcp+agent`)

**Purpose**
Create an AI agent that can safely discover and invoke MCP tools.

#### `agent.py`

* Connects to the MCP server
* Dynamically discovers tools at runtime
* Converts MCP tools into LangChain `StructuredTool`s
* Uses LangGraph for explicit state transitions
* Avoids ReAct loops and infinite execution

#### `worker.py`

* Wraps the tool-based agent into a **stateless execution unit**
* Handles a single query at a time
* Designed for orchestration, not conversation

#### `test_worker.py`

* Validates the tool worker independently

---

### 3️⃣ RAG System (`task3-rag-system`)

**Purpose**
Answer internal knowledge questions without hallucination.

#### `rag_pipeline.py`

* Loads source documents
* Chunks text with overlap
* Generates embeddings
* Builds and persists a FAISS vector store

#### `rag_agent.py`

* Conversational RAG agent
* Uses only retrieved context for answers
* Explicitly handles missing information

#### `rag_worker.py`

* Stateless RAG execution unit
* Loads the FAISS index
* Executes one retrieval + generation cycle

#### `test_rag_worker.py`

* Validates RAG behavior independently

---

### 4️⃣ Multi-Agent Orchestration (`multi-agent-orchestration`)

This layer enables **true agent-to-agent coordination**.

#### 🧠 `manager.py` — Planner Agent

* Interprets user intent
* Breaks queries into structured tasks
* Decides between tool-based and RAG-based execution
* Produces machine-readable task plans
* Does not execute tasks

#### 🚦 `router.py`

* Receives structured tasks
* Routes each task to the appropriate worker
* Acts as the agent-to-agent communication layer

#### 🎼 `orchestrator.py`

* Entry point for user interaction
* Coordinates planning, execution, and aggregation
* Combines multiple agent outputs into a final response
* Handles greetings and no-op queries safely

#### 📑 `schemas.py`

* Defines task and result data models
* Enforces correctness and structure across agents

#### 🧪 `test_orchestrator.py`

* Executes the complete system end-to-end

---

## ▶️ How to Run the System

### Step 1: Activate Virtual Environment

```bat
cd multi-agent-orchestration
.venv\Scripts\activate
```

---

### Step 2: Initialize RAG Vector Store (Required)

```bat
cd ../task3-rag-system
python rag_pipeline.py
```

This builds and saves the FAISS index used by the RAG worker.

---

### Step 3: Run the Orchestrator

```bat
cd ../multi-agent-orchestration
python test_orchestrator.py
```

---

## 🧪 Sample Queries and Outputs

### Example 1: Greeting (No Agent Execution)

**Input**

```
hey
```

**Output**

```
Hello! I can help with company policies or live information like weather, stock, search.
```

---

### Example 2: Tool-Only Query

**Input**

```
what is the weather in Bangalore?
```

**Output**

```
Live Data:
The current weather in Bangalore is clear sky with a temperature of 23.48°C,
a feels-like temperature of 22.85°C, a humidity of 37%, a pressure of 1013 mbar,
and a wind speed of 4.66 m/s.
```

---

### Example 3: RAG-Only Query

**Input**

```
what is the leave policy?
```

**Output**

```
Policy Information:
The company provides the following types of leave:

- Casual Leave: 12 days per year
- Sick Leave: 10 days per year
- Earned Leave: 15 days per year

Unused earned leave can be carried forward to the next year,
subject to company limits.
```

---

### Example 4: Mixed Query (True Multi-Agent Execution)

**Input**

```
what is the leave policy and what's the weather in Bangalore?
```

**Output**

```
Policy Information:
Casual Leave: 12 days
Sick Leave: 10 days
Earned Leave: 15 days

Live Data:
The current weather in Bangalore is clear sky with a temperature of 23.48°C
and a wind speed of 4.66 m/s.
```

This demonstrates **task decomposition, agent routing, and result aggregation**.

---

## 🏁 Summary

This project showcases:

* Tool infrastructure using MCP
* Safe, controlled AI agents
* Grounded RAG-based retrieval
* Stateless worker abstractions
* Manager–router–worker orchestration
* Deterministic multi-agent execution

Each component is independently testable and cleanly integrated, reflecting **real-world AI system engineering practices** rather than prompt-only experimentation.

---
