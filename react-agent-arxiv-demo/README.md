# LangChain ReAct Agent with arXiv Search Tool

A Streamlit application demonstrating an **AI Agent workflow using LangChain ReAct Agent, OpenAI LLM, and external tools**.

This project shows how an AI agent can reason about a task, decide when to use a tool, execute the tool, and generate a final response.

The application uses the **arXiv search tool** to find research papers related to AI topics.

---

# Features

- LangChain ReAct Agent implementation
- Tool calling with arXiv search
- AI reasoning workflow
- AgentExecutor management
- OpenAI LLM integration
- Research paper search assistant
- Streamlit user interface

---

# Tech Stack

- Python
- Streamlit
- LangChain
- OpenAI
- ReAct Agent
- arXiv Tool

---

# Project Structure

```
react-agent-arxiv-demo/

│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
└── .streamlit/
    └── secrets.toml
```

---

# Installation and Setup

## 1. Clone Repository

```bash
git clone https://github.com/jayanthibs/react-agent-arxiv-demo.git

cd react-agent-arxiv-demo
```

---

## 2. Create Virtual Environment

Create a virtual environment named `myenv`.

```bash
python -m venv myenv
```

---

## 3. Activate Virtual Environment

### Windows

```bash
myenv\Scripts\activate
```

### Mac/Linux

```bash
source myenv/bin/activate
```

---

## 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Configure OpenAI API Key

Create:

```
.streamlit/secrets.toml
```

Add:

```toml
OPENAI_API_KEY="your_openai_api_key"
```

---

# Run Application

Start Streamlit:

```bash
streamlit run app.py
```

---

# Application Workflow

```
User Question

      ↓

ReAct Agent

      ↓

Reason About Task

      ↓

Select Tool

      ↓

arXiv Search Tool

      ↓

Retrieve Research Information

      ↓

Generate Final Answer
```

---

# What is ReAct Agent?

ReAct stands for:

```
Reason + Act
```

It allows an LLM to:

1. Think about the problem
2. Decide what action is needed
3. Use external tools
4. Observe tool results
5. Generate the final answer

---

# ReAct Workflow Example

User Question:

```
Find papers on Generative AI
```

Agent Process:

```
Thought:
I need research information.

Action:
Use arXiv search tool.

Observation:
Retrieve research papers.

Final Answer:
Provide relevant papers.
```

---

# How It Works

## 1. Initialize LLM

The application uses OpenAI as the reasoning engine.

```python
OpenAI(
    temperature=0
)
```

Temperature is set to 0 for more consistent responses.

---

## 2. Load Agent Prompt

The ReAct prompt defines how the agent should:

- Reason
- Select tools
- Execute actions
- Return answers

---

## 3. Load Tools

The application uses:

```
arXiv Search Tool
```

This allows the agent to search scientific research papers.

---

## 4. Create ReAct Agent

The agent connects:

```
LLM
 +
Tools
 +
Prompt
```

Workflow:

```
Question
   |
   ↓
Agent Reasoning
   |
   ↓
Tool Selection
   |
   ↓
Tool Execution
   |
   ↓
Final Response
```

---

## 5. Agent Executor

AgentExecutor manages:

- Agent execution loop
- Tool calls
- Intermediate steps
- Final response

---

# Example Queries

Try asking:

```
Find papers on Generative AI

Find papers on Agentic AI

Latest research on Large Language Models

Research papers on RAG

Papers on LLM Fine Tuning
```

---

# Concepts Demonstrated

## Agents

Agents are AI systems that can decide what actions to take instead of only generating text.

---

## Tools

Tools extend LLM capabilities.

Examples:

- Search engines
- Databases
- APIs
- Calculators

---

## ReAct Pattern

The agent follows:

```
Reason → Act → Observe → Answer
```

---

# Agent vs Chain

## Chain

A chain follows a fixed workflow.

Example:

```
Prompt
 ↓
LLM
 ↓
Output
```

---

## Agent

An agent dynamically decides actions.

Example:

```
Question
 ↓
Reason
 ↓
Choose Tool
 ↓
Execute
 ↓
Answer
```

---

# Future Enhancements

- Add multiple tools
- Add web search capability
- Add calculator tool
- Add database tools
- Add conversational memory
- Build multi-agent workflows using LangGraph

---

# Requirements

- Python 3.10+
- OpenAI API Key

---

# Author

**Jayanthi Balasubramani**

Full Stack Developer | Generative AI Enthusiast