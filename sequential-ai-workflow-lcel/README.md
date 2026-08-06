# Sequential AI Workflow using LangChain LCEL

A Streamlit application demonstrating a **multi-step AI workflow** using **LangChain LCEL, OpenAI Chat Models, PromptTemplate, and Output Parsers**.

The application creates an AI business idea generation pipeline that produces:

1. Startup Name
2. Company Slogan
3. Business Description

using multiple connected LLM chains.

---

## Features

- Multi-step AI workflow
- PromptTemplate usage
- ChatOpenAI integration
- LCEL chain composition
- Output parsing
- Sequential LLM processing
- Interactive Streamlit interface

---

## Tech Stack

- Python
- Streamlit
- LangChain
- OpenAI GPT-4o-mini
- LangChain Expression Language (LCEL)

---

## Project Structure

```
sequential-ai-workflow-lcel/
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
git clone https://github.com/jayanthibs/sequential-ai-workflow-lcel.git

cd sequential-ai-workflow-lcel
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
User Input
(Business Domain)

        ↓

PromptTemplate 1
Generate Startup Name

        ↓

ChatOpenAI

        ↓

Startup Name


        ↓

PromptTemplate 2
Generate Slogan

        ↓

ChatOpenAI

        ↓

Company Slogan


        ↓

PromptTemplate 3
Generate Description

        ↓

ChatOpenAI

        ↓

Business Description
```

---

# How It Works

## Step 1: User Input

The user enters a business domain.

Example:

```
AI Education
```

---

## Step 2: Generate Startup Name

The first chain creates a company name.

Prompt:

```
Generate a creative startup company name for {business_domain}.
```

Output example:

```
EduNova AI
```

---

## Step 3: Generate Company Slogan

The second chain uses the generated company name.

Prompt:

```
Generate a catchy slogan for the company named {startup_name}.
```

Output example:

```
"Transforming Learning Through Artificial Intelligence"
```

---

## Step 4: Generate Business Description

The third chain combines previous outputs.

Input:

```
Company Name
+
Slogan
```

Output:

```
A short business description for the startup.
```

---

# LCEL Workflow

This project uses LangChain Expression Language.

Example:

```python
chain = prompt | llm | parser
```

The pipe operator connects multiple components together.

Workflow:

```
Prompt
  |
  ↓
LLM
  |
  ↓
Output Parser
```

---

# Concepts Demonstrated

## PromptTemplate

Creates reusable prompts with dynamic variables.

Example:

```
Generate a startup name for {business_domain}
```

---

## ChatOpenAI

Connects the application with OpenAI chat models.

---

## Output Parser

Converts AI responses into clean text output.

---

## LCEL

LangChain Expression Language provides a simple way to compose AI workflows.

Benefits:

- Clean syntax
- Easy chaining
- Better composition
- Streaming support
- Easier debugging

---

# Simple Chain vs Sequential Workflow

## Simple Chain

Example:

```
Prompt
 ↓
LLM
 ↓
Output
```

---

## Sequential Workflow

Example:

```
Input
 ↓
Chain 1
 ↓
Output
 ↓
Chain 2
 ↓
Output
 ↓
Chain 3
 ↓
Final Result
```

This project demonstrates a multi-step AI pipeline.

---

# Example Input

```
Healthcare Technology
```

Output:

```
Startup Name:
HealthAI Labs

Slogan:
"Building the Future of Digital Healthcare"

Description:
An AI-powered healthcare platform...
```

---

# Future Enhancements

- Add user conversation memory
- Add agent-based workflow
- Add LangGraph workflow
- Add database storage
- Add multiple AI providers
- Add image generation for startup logos

---

# Requirements

- Python 3.10+
- OpenAI API Key

---

# Author

**Jayanthi Balasubramani**

Full Stack Developer | Generative AI Enthusiast