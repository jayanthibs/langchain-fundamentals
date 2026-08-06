# RAG Retrieval Pipeline with LangChain and FAISS

A Streamlit application demonstrating the **retrieval component of Retrieval-Augmented Generation (RAG)** using **LangChain, OpenAI Embeddings, and FAISS Vector Store**.

This project shows how documents are loaded, split into chunks, converted into embeddings, stored in a vector database, and retrieved based on user queries.

---

## Features

- Load text documents
- Split documents into smaller chunks
- Generate embeddings using OpenAI Embeddings
- Store embeddings in FAISS Vector Store
- Create a Retriever
- Perform semantic similarity search
- Retrieve relevant document chunks based on user questions
- Display retrieved content using Streamlit UI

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
rag-faiss-retrieval-demo/
│
├── app.py
├── state_of_union.txt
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
git clone https://github.com/jayanthibs/rag-faiss-retrieval-demo.git

cd rag-faiss-retrieval-demo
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

Install required packages:

```bash
pip install -r requirements.txt
```

---

# Configure OpenAI API Key

Create a Streamlit secrets file:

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

The application loads the text document using LangChain's `TextLoader`.

Flow:

```
Text File
    ↓
LangChain Document Object
```

The document is converted into LangChain Document format for further processing.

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

Chunking improves retrieval performance because the system searches smaller meaningful sections instead of the complete document.

---

## 3. Generate Embeddings

The text chunks are converted into numerical vector representations using:

```
OpenAIEmbeddings
```

Example:

```
Text Content
      |
      ↓
Embedding Model
      |
      ↓
Vector Representation
```

These vectors capture the semantic meaning of the document.

---

## 4. FAISS Vector Store

FAISS (Facebook AI Similarity Search) stores embeddings and performs efficient similarity searches.

Flow:

```
Document Chunks
        |
        ↓
Embedding Vectors
        |
        ↓
FAISS Index
```

When a user enters a question, FAISS compares the query embedding with stored document embeddings.

---

## 5. Retriever

The retriever searches the FAISS vector database and returns the most relevant document chunks.

Example:

User Query:

```
What did the president say about education?
```

Retrieval Process:

```
User Question
        |
        ↓
Convert Query into Embedding
        |
        ↓
Search FAISS Vector Store
        |
        ↓
Return Relevant Document Chunks
```

---

# Example Questions

After loading the document, try asking:

```
What is the main topic of this document?

Summarize the speech.

What are the important points?

What did the president mention about healthcare?

Explain the key information from this document.
```

---

# Concepts Demonstrated

## Document Loader

Loads external documents into LangChain Document objects.

---

## Text Splitter

Breaks large documents into smaller chunks for better retrieval.

---

## Embeddings

Converts text into numerical vectors that represent semantic meaning.

---

## Vector Store

Stores embeddings and enables similarity-based search.

---

## Retriever

Finds the most relevant document chunks based on user queries.

---

# RAG Retrieval vs Complete RAG Application

This project demonstrates the **retrieval stage of RAG**.

Current Pipeline:

```
Document
    |
    ↓
Text Splitting
    |
    ↓
Embeddings
    |
    ↓
FAISS Vector Store
    |
    ↓
Retriever
    |
    ↓
Relevant Context
```

A complete RAG application adds an LLM to generate answers:

```
Document
    |
    ↓
Vector Store
    |
    ↓
Retriever
    |
    ↓
Context
    |
    ↓
LLM
    |
    ↓
Generated Answer
```

---

# Future Enhancements

- Add GPT response generation
- Convert into a conversational RAG chatbot
- Add PDF document support
- Add multiple document upload
- Add chat history memory
- Add source citations
- Add other vector databases like Chroma or Pinecone

---

# Requirements

- Python 3.10+
- OpenAI API Key

---

# Author

**Jayanthi Balasubramani**

Full Stack Developer | Generative AI Enthusiast