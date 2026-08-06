# 📚 Streamlit RAG Application using LangChain + FAISS
# ============================================================
# IMPORT REQUIRED LIBRARIES
# ============================================================
# Streamlit is used to create web applications
import streamlit as st  

# TextLoader is used to load text documents
#from langchain.document_loaders import TextLoader

from langchain_community.document_loaders import TextLoader

# CharacterTextSplitter is used to split large text
# into smaller chunks
#from langchain.text_splitter import CharacterTextSplitter

from langchain_text_splitters import CharacterTextSplitter

# FAISS is a vector database used for similarity search
#from langchain.vectorstores import FAISS

from langchain_community.vectorstores import FAISS


# OpenAIEmbeddings converts text into vector embeddings
from langchain_openai import OpenAIEmbeddings

# ============================================================
# STREAMLIT PAGE CONFIGURATION
# ============================================================
# Configure page title, icon, and layout
st.set_page_config(
    page_title="RAG with FAISS",
    page_icon="📚",
    layout="wide"
)

# ============================================================
# APPLICATION TITLE
# ============================================================
st.title("📚 RAG Application using FAISS")
st.write(
    "This demo shows how Retrieval-Augmented Generation "
    "(RAG) works using LangChain, OpenAI Embeddings, "
    "and FAISS Vector Store."
)

# ============================================================
# SIDEBAR SECTION
# ============================================================
st.sidebar.header("📌 About This Application")
st.sidebar.write("""
This application demonstrates:
✅ Loading documents  
✅ Splitting text into chunks  
✅ Creating embeddings  
✅ Storing vectors in FAISS  
✅ Retrieving relevant documents  
""")

# ============================================================
# STEP 1 : LOAD DOCUMENT
# ============================================================
st.header("Step 1 : Load Document")
# Load the text document
loader = TextLoader("state_of_union.txt")
# Read the document
documents = loader.load()
# Display success message
st.success("Document Loaded Successfully ✅")

# Show sample content from the document
st.subheader("Sample Document Content")
st.write(documents[0].page_content[:500])

# ============================================================
# STEP 2 : SPLIT TEXT INTO CHUNKS
# ============================================================
st.header("Step 2 : Split Text into Chunks")
# Create text splitter object
# chunk_size = number of characters in one chunk
# chunk_overlap = overlap between chunks
text_splitter = CharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=0
)
# Split the document into smaller chunks
texts = text_splitter.split_documents(documents)
# Display number of chunks created
st.success(f"Total Chunks Created : {len(texts)}")

# Show first chunk
st.subheader("First Chunk")
st.write(texts[0].page_content)

# ============================================================
# STEP 3 : CREATE EMBEDDINGS
# ============================================================
st.header("Step 3 : Create Embeddings")
# Create embedding model object
embeddings = OpenAIEmbeddings()
st.info("Converting text chunks into vector embeddings...")

# Convert text chunks into embeddings
# Embeddings are numerical vector representations of text
text_embeddings = embeddings.embed_documents(
    [text.page_content for text in texts]
)
# Success message
st.success("Embeddings Created Successfully ✅")

# ============================================================
# STEP 4 : STORE EMBEDDINGS IN FAISS
# ============================================================
st.header("Step 4 : Store Embeddings in FAISS")
# Store text chunks and embeddings in FAISS vector database
faiss_index = FAISS.from_texts(
    [text.page_content for text in texts],
    embeddings
)
# Success message
st.success("FAISS Vector Store Created Successfully ✅")

# ============================================================
# STEP 5 : CREATE RETRIEVER
# ============================================================
st.header("Step 5 : Create Retriever")
# Retriever helps retrieve similar chunks
# from the FAISS vector database
retriever = faiss_index.as_retriever()
st.success("Retriever Created Successfully ✅")

# ============================================================
# STEP 6 : USER QUESTION INPUT
# ============================================================
st.header("Step 6 : Ask Questions from the Document")
# Text input box for user query
query = st.text_input(
    "Enter your question",
    placeholder="Example: What did the president say about Ketanji Brown Jackson?"
)

# ============================================================
# STEP 7 : RETRIEVE RELEVANT DOCUMENTS
# ============================================================
if st.button("Retrieve Relevant Documents"):
    # Check whether user entered a question
    if query:
        # Spinner animation while searching
        with st.spinner("Searching relevant chunks..."):
            # Retrieve similar documents
            # docs = retriever.get_relevant_documents(query)
            docs = retriever.invoke(query)
        # Success message
        st.success("Relevant Documents Retrieved Successfully ✅")

        # ====================================================
        # DISPLAY RETRIEVED DOCUMENTS
        # ====================================================
        for i, doc in enumerate(docs):
            st.subheader(f"Relevant Chunk {i+1}")
            # Display retrieved chunk content
            st.write(doc.page_content)
            st.divider()
    else:
        # Warning if no question entered
        st.warning("Please enter a question")

# ============================================================
# FOOTER
# ============================================================
st.markdown("---")
st.write("Built using Streamlit + LangChain + OpenAI + FAISS")