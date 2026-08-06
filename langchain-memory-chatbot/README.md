# Conversational AI Chatbot using LangChain Memory

A Streamlit-based conversational AI chatbot demonstrating how to maintain conversation context using **LangChain ConversationBufferMemory and ConversationChain**.

This project shows how an AI application can remember previous user messages and provide context-aware responses.

---

## Features

- Interactive AI chatbot
- Conversation history tracking
- Context retention using memory
- LangChain ConversationChain
- ConversationBufferMemory
- OpenAI Chat Model integration
- Streamlit user interface
- Clear conversation functionality

---

## Tech Stack

- Python
- Streamlit
- LangChain
- OpenAI GPT-4o-mini
- ConversationBufferMemory

---

## Project Structure

```
langchain-memory-chatbot/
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
git clone https://github.com/jayanthibs/langchain-memory-chatbot.git

cd langchain-memory-chatbot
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

---

# Application Workflow

```
User Message
      |
      ↓
ConversationChain
      |
      ↓
ConversationBufferMemory
      |
      ↓
ChatOpenAI Model
      |
      ↓
AI Response
      |
      ↓
Store Conversation History
```

---

# How It Works

## 1. User Input

The user enters a message:

Example:

```
My name is Jayanthi
```

---

## 2. Conversation Memory

`ConversationBufferMemory` stores previous conversation messages.

Example:

```
User:
My name is Jayanthi

AI:
Nice to meet you Jayanthi!
```

Later:

```
User:
What is my name?
```

The AI can answer:

```
Your name is Jayanthi.
```

because the previous conversation is stored in memory.

---

## 3. ConversationChain

`ConversationChain` connects:

```
User Input
     |
     ↓
Memory
     |
     ↓
LLM
     |
     ↓
Response
```

It automatically sends previous conversation context along with the new question.

---

## 4. Session State

Streamlit reruns the application whenever the user interacts with the UI.

`st.session_state` is used to preserve:

- Memory object
- Conversation chain
- Chat history

between Streamlit reruns.

---

# Concepts Demonstrated

## ConversationBufferMemory

Stores the complete conversation history.

Example:

```
Human:
Explain AI

AI:
AI is...

Human:
Give examples

AI:
Examples include...
```

The previous messages are passed to the model.

---

## ConversationChain

A LangChain chain designed for conversational applications.

It combines:

```
LLM + Memory
```

to create context-aware conversations.

---

## Context Retention

Without memory:

```
User:
My name is Alex

User:
What is my name?

AI:
I don't know
```

With memory:

```
User:
My name is Alex

User:
What is my name?

AI:
Your name is Alex
```

---

# Memory Workflow

```
Conversation Start

      ↓

User Message

      ↓

Save Message in Memory

      ↓

Send History + New Question to LLM

      ↓

Generate Response

      ↓

Store AI Response
```

---

# Example Conversation

User:

```
I am learning Generative AI
```

AI:

```
That's great! Generative AI is an exciting field.
```

User:

```
What am I learning?
```

AI:

```
You are learning Generative AI.
```

---

# Future Enhancements

- Add chat export functionality
- Add persistent database memory
- Add user authentication
- Add long-term memory
- Add RAG + Memory combination
- Add LangGraph workflows

---

# Requirements

- Python 3.10+
- OpenAI API Key

---

# Author

**Jayanthi Balasubramani**

Full Stack Developer | Generative AI Enthusiast