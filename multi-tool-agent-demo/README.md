# LangChain Multi-Tool AI Agent with Python and Wikipedia

A Streamlit application demonstrating how to build an **AI Agent using LangChain with multiple tools**.

The agent can automatically decide which tool to use based on the user's query.

This project demonstrates:

- LangChain Agents
- Tool Calling
- Python Code Execution
- Wikipedia Search
- OpenAI Chat Models
- Agent Decision Making

---

# Features

- AI agent with multiple tools
- Automatic tool selection
- Python calculation support
- Wikipedia information retrieval
- ReAct-style reasoning
- Streamlit user interface
- OpenAI integration

---

# Tech Stack

- Python
- Streamlit
- LangChain
- OpenAI GPT-4o-mini
- Wikipedia API
- Python REPL Tool

---

# Project Structure

```
multi-tool-agent-demo/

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
git clone https://github.com/jayanthibs/multi-tool-agent-demo.git

cd multi-tool-agent-demo
```

---

## 2. Create Virtual Environment

Create virtual environment:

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

LangChain Agent

       ↓

Analyze User Intent

       ↓

Select Required Tool

       ↓

Execute Tool

       ↓

Return Final Answer
```

---

# Tools Used

## 1. Python REPL Tool

The Python tool allows the agent to execute Python expressions.

Example:

User:

```
What is 45 multiplied by 89?
```

Agent:

```
Uses Python Tool

45 * 89

Returns:

4005
```

---

## 2. Wikipedia Tool

The Wikipedia tool retrieves general knowledge information.

Example:

User:

```
Who is Elon Musk?
```

Agent:

```
Selects Wikipedia Tool

Retrieves information

Generates response
```

---

# How LangChain Agent Works

Unlike a normal chain, an agent does not follow a fixed workflow.

A chain:

```
Input
 ↓
Prompt
 ↓
LLM
 ↓
Output
```

An agent:

```
User Question

       ↓

Reason About Task

       ↓

Choose Tool

       ↓

Execute Tool

       ↓

Observe Result

       ↓

Generate Answer
```

---

# Agent Decision Examples

## Mathematical Question

Input:

```
Calculate square root of 625
```

Agent:

```
Choose Python Tool

Execute calculation

Return answer
```

---

## Knowledge Question

Input:

```
Explain Artificial Intelligence
```

Agent:

```
Choose Wikipedia Tool

Retrieve information

Generate response
```

---

# Concepts Demonstrated

## Agents

Agents are AI systems that can decide what actions to perform.

---

## Tools

Tools extend LLM capabilities.

Examples:

- APIs
- Search engines
- Databases
- Calculators
- Python execution

---

## Tool Calling

The LLM decides:

```
Which tool should I use?
```

based on the user's request.

---

## ReAct Pattern

The agent follows:

```
Reason
 ↓
Act
 ↓
Observe
 ↓
Answer
```

---

# Agent vs Chain

## Chain

Fixed workflow:

```
Prompt
 ↓
LLM
 ↓
Output
```

---

## Agent

Dynamic workflow:

```
Question
 ↓
Reasoning
 ↓
Tool Selection
 ↓
Execution
 ↓
Answer
```

---

# Example Queries

Try asking:

```
What is 45 multiplied by 89?

Who is Elon Musk?

Calculate square root of 625

Explain Artificial Intelligence

What is the population of India?
```

---

# Future Enhancements

- Add more tools
- Add web search
- Add database querying
- Add memory support
- Add multi-agent collaboration
- Convert into LangGraph workflow

---

# Requirements

- Python 3.10+
- OpenAI API Key

---

# Author

**Jayanthi Balasubramani**

Full Stack Developer | Generative AI Enthusiast