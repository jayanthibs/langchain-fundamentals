# LangChain Retriever Demo with FAISS Vector Store

A simple LangChain application demonstrating how to build a **document retrieval pipeline** using **Streamlit, LangChain, OpenAI Embeddings, and FAISS Vector Store**.

This project demonstrates how documents are loaded, split into chunks, converted into embeddings, stored in a vector database, and retrieved based on user queries.

---

## Features

- Upload text documents (`.txt`)
- Load documents using LangChain TextLoader
- Split documents into smaller chunks
- Generate embeddings using OpenAI Embeddings
- Store embeddings using FAISS Vector Database
- Perform semantic similarity search using Retriever
- Display relevant document chunks based on user queries

---

## Tech Stack

- Python
- Streamlit
- LangChain
- OpenAI Embeddings
- FAISS Vector Database

---

## Project Structure

```
langchain-retriever-demo/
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

## 1. Clone the Repository

```bash
git clone https://github.com/jayanthibs/langchain-retriever-demo.git

cd langchain-retriever-demo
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

Create the following file:

```
.streamlit/secrets.toml
```

Add your OpenAI API key:

```toml
OPENAI_API_KEY="your_openai_api_key"
```

---

# Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your browser.

---

# Application Workflow

```
Text Document
      |
      ↓
Document Loader
      |
      ↓
Text Splitter
      |
      ↓
OpenAI Embeddings
      |
      ↓
FAISS Vector Store
      |
      ↓
Retriever
      |
      ↓
Relevant Document Chunks
```

---

# How It Works

## 1. Document Loading

The uploaded text file is loaded using LangChain's `TextLoader`.

Flow:

```
Text File
    ↓
LangChain Document Object
```

The document is converted into a LangChain Document format for further processing.

---

## 2. Text Splitting

Large documents are divided into smaller chunks using:

```
CharacterTextSplitter
```

Configuration:

```
chunk_size = 1000
chunk_overlap = 0
```

Chunking helps improve search accuracy by allowing the system to retrieve smaller relevant sections instead of searching the entire document.

---

## 3. Generate Embeddings

The text chunks are converted into numerical vectors using:

```
OpenAIEmbeddings
```

Example:

```
Text:
"LangChain helps build LLM applications"

        ↓

Embedding Vector:

[0.023, 0.145, -0.324, ...]
```

These vectors represent the semantic meaning of the text.

---

## 4. FAISS Vector Store

FAISS (Facebook AI Similarity Search) stores the generated embeddings and enables fast similarity search.

Flow:

```
Text Chunks
      ↓
Embeddings
      ↓
FAISS Index
```

When a user enters a query, FAISS searches for the closest matching vectors.

---

## 5. Retriever

The retriever searches the vector database and returns the most relevant document chunks.

Example:

User Query:

```
"What are the main features?"
```

Retriever:

```
User Query
      ↓
Convert Query into Embedding
      ↓
Search FAISS Database
      ↓
Return Similar Document Chunks
```

---

# Example Questions

After uploading a text file, try asking:

```
Summarize this document

What are the important points?

Explain the main topic

List the key features

What information is mentioned about this topic?
```

---

# Concepts Demonstrated

## Document Loader

Loads external documents into LangChain Document objects.

---

## Text Splitter

Breaks large documents into smaller chunks for efficient retrieval.

---

## Embeddings

Converts text into numerical vectors that capture semantic meaning.

---

## Vector Store

Stores embeddings and provides similarity search capabilities.

---

## Retriever

Finds the most relevant document chunks based on user queries.

---

# Retriever vs RAG

This project demonstrates the **retrieval component of RAG**.

Current implementation:

```
Document
    ↓
Text Splitting
    ↓
Embeddings
    ↓
Vector Store
    ↓
Retriever
    ↓
Relevant Documents
```

A complete RAG application adds an LLM for generating answers:

```
Document
    ↓
Vector Store
    ↓
Retriever
    ↓
Context
    ↓
LLM
    ↓
Generated Response
```

---

# Future Enhancements

- Add GPT response generation
- Convert into complete RAG chatbot
- Add PDF document support
- Add conversational memory
- Support multiple documents
- Add source citations
- Add different vector databases like Chroma or Pinecone

---

# Requirements

- Python 3.10+
- OpenAI API Key

---

# Author

**Jayanthi Balasubramani**

Full Stack Developer | Generative AI Enthusiast