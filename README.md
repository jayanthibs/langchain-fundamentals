# LangChain Fundamentals

A collection of hands-on LangChain demos showcasing core concepts for building LLM-powered applications. This repository covers memory, retrieval, agents, Retrieval-Augmented Generation (RAG), LangChain Expression Language (LCEL), and multi-step AI workflows.

---

## Demos

### 1. LangChain Memory Chatbot
**Folder:** `langchain-memory-chatbot`

Builds a conversational chatbot using LangChain memory components to retain context across multiple user interactions.

**Topics Covered**
- Conversation Memory
- Context Retention
- Prompt Templates
- Chat Models

---

### 2. LangChain Retriever Demo
**Folder:** `langchain-retriever-demo`

Demonstrates how retrievers fetch relevant documents from a knowledge base before generating responses.

**Topics Covered**
- Document Retrieval
- Vector Stores
- Similarity Search
- Retriever Interfaces

---

### 3. Multi-Tool Agent Demo
**Folder:** `multitool-agent-demo`

Implements an intelligent agent capable of selecting and invoking multiple tools to complete user tasks.

**Topics Covered**
- LangChain Agents
- Tool Calling
- Agent Executor
- Decision Making

---

### 4. RAG with FAISS Retrieval
**Folder:** `rag-faiss-retrieval-demo`

Demonstrates a Retrieval-Augmented Generation (RAG) pipeline using FAISS for semantic document retrieval.

**Topics Covered**
- RAG Pipeline
- FAISS Vector Store
- Embeddings
- Semantic Search

---

### 5. ReAct Agent with ArXiv
**Folder:** `react-agent-arxiv-demo`

Builds a ReAct (Reason + Act) agent capable of searching ArXiv papers and answering research-related questions.

**Topics Covered**
- ReAct Pattern
- ArXiv Tool Integration
- Tool Calling
- Research Assistance

---

### 6. Sequential AI Workflow using LCEL
**Folder:** `sequential-ai-workflow-lcel`

Creates sequential AI pipelines using the LangChain Expression Language (LCEL), chaining multiple processing steps together.

**Topics Covered**
- LCEL
- Runnable Sequences
- Prompt Chaining
- Output Parsing

---

### 7. Startup Name Generator using LCEL
**Folder:** `startup-name-generator-lcel`

Generates creative startup names by composing prompts and models using LangChain Expression Language.

**Topics Covered**
- LCEL
- Prompt Templates
- Output Parsers
- Runnable Pipelines

---

## Technologies

- Python
- LangChain
- LangChain Expression Language (LCEL)
- OpenAI API
- FAISS
- Vector Embeddings
- Prompt Engineering

---

## Repository Structure

```
langchain-fundamentals/
│
├── README.md│
├── langchain-memory-chatbot/
├── langchain-retriever-demo/
├── multi-tool-agent-demo/
├── rag-faiss-retrieval-demo/
├── react-agent-arxiv-demo/
├── sequential-ai-workflow-lcel/
└── startup-name-generator-lcel/
```

---

## Learning Outcomes

This repository demonstrates how to:

- Build conversational chatbots with memory
- Retrieve relevant documents using retrievers
- Develop Retrieval-Augmented Generation (RAG) pipelines
- Create AI agents capable of using external tools
- Implement ReAct-based reasoning agents
- Chain prompts and models using LCEL
- Design sequential AI workflows
- Integrate vector databases with LangChain

---

## Future Improvements

- Add LangGraph workflows
- Integrate additional vector databases (Chroma, Pinecone)
- Implement streaming responses
- Add conversational RAG with persistent memory
- Expand multi-agent orchestration examples

---

## License

This repository is intended for educational and learning purposes.