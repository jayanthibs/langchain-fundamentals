# AI Startup Name Generator using LangChain LCEL

An AI-powered Streamlit application that generates creative startup names based on a user's business domain using **LangChain, OpenAI, PromptTemplate, and LCEL (LangChain Expression Language)**.

This project demonstrates how to build a simple LangChain chain by connecting a prompt template, LLM, and output parser.

---

## Features

- Generate creative startup names using AI
- Accept dynamic user input
- Use LangChain PromptTemplate
- Integrate OpenAI LLM
- Process output using StrOutputParser
- Build a simple LCEL chain
- Interactive Streamlit interface

---

## Tech Stack

- Python
- Streamlit
- LangChain
- OpenAI
- LangChain Expression Language (LCEL)

---

## Project Structure

```
startup-name-generator-lcel/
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
git clone https://github.com/jayanthibs/startup-name-generator-lcel.git

cd startup-name-generator-lcel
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

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

---

# Application Workflow

```
User Input
     |
     ↓
PromptTemplate
     |
     ↓
OpenAI LLM
     |
     ↓
Output Parser
     |
     ↓
Generated Startup Name
```

---

# How It Works

## 1. User Input

The user enters a startup category.

Example:

```
sustainable energy solutions
```

---

## 2. PromptTemplate

LangChain PromptTemplate creates a dynamic prompt.

Example:

```
What would be an innovative name for a startup focusing on {product}?
```

The placeholder `{product}` is replaced with the user's input.

Example:

```
What would be an innovative name for a startup focusing on sustainable energy solutions?
```

---

## 3. OpenAI LLM

The prompt is sent to the OpenAI language model.

Configuration:

```
temperature = 0.7
```

Higher temperature allows more creative responses.

---

## 4. Output Parser

`StrOutputParser` converts the model response into clean text output.

Flow:

```
LLM Response
      |
      ↓
Output Parser
      |
      ↓
Readable Text
```

---

## 5. LCEL Chain

The application uses LangChain Expression Language (LCEL).

Chain:

```
PromptTemplate | LLM | OutputParser
```

Equivalent workflow:

```
Input
  |
  ↓
Create Prompt
  |
  ↓
Send to Model
  |
  ↓
Format Output
```

---

# Example

Input:

```
Healthcare Technology
```

Output:

```
HealthNova AI
CareFusion Labs
MedTech Horizon
```

---

# Concepts Demonstrated

## PromptTemplate

Creates reusable prompts with dynamic variables.

---

## LLM

Connects LangChain applications with language models.

---

## Output Parser

Formats LLM responses into usable output.

---

## LCEL

A modern LangChain approach for creating chains using the pipe operator.

Example:

```python
chain = prompt | llm | parser
```

---

# LCEL vs Traditional Chain

Traditional LangChain:

```
Prompt
 ↓
LLMChain
 ↓
Output
```

Modern LCEL:

```
Prompt | LLM | Parser
```

LCEL provides:

- Cleaner syntax
- Better composition
- Streaming support
- Easier debugging

---

# Future Enhancements

- Generate startup descriptions
- Add industry selection
- Add logo generation
- Add marketing slogan generation
- Add multiple LLM providers
- Add chat history

---

# Requirements

- Python 3.10+
- OpenAI API Key

---

# Author

**Jayanthi Balasubramani**

Full Stack Developer | Generative AI Enthusiast