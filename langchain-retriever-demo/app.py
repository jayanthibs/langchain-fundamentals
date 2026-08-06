#LangChain Retriever Demo with Streamlit

import streamlit as st
from langchain.text_splitter import CharacterTextSplitter
from langchain.document_loaders import TextLoader
from langchain.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
# import os


# =========================================================
# STREAMLIT PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="LangChain Retriever Demo",
    layout="wide"
)

st.title("LangChain Retriever Example")
st.markdown("## FAISS Vector Database + OpenAI Embeddings + Retriever")

# =========================================================
# OPENAI API KEY
# =========================================================

api_key = st.secrets["OPENAI_API_KEY"]

# =========================================================
# FILE UPLOAD
# =========================================================

uploaded_file = st.file_uploader(
    "Upload a Text File",
    type=["txt"]
)

# =========================================================
# PROCESS FILE
# =========================================================

if uploaded_file is not None and api_key:

    # Save uploaded file temporarily
    with open("temp_text.txt", "wb") as f:
        f.write(uploaded_file.getbuffer())

    st.success("File Uploaded Successfully")

    # =====================================================
    # LOAD DOCUMENT
    # =====================================================

    st.subheader("Step 1: Loading Document")

    loader = TextLoader("temp_text.txt")

    documents = loader.load()

    st.write(documents)

    # =====================================================
    # TEXT SPLITTING
    # =====================================================

    st.subheader("Step 2: Splitting Document into Chunks")

    text_splitter = CharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=0
    )

    texts = text_splitter.split_documents(documents)

    st.write(f"Number of Chunks Created: {len(texts)}")

    # Display chunks
    for i, chunk in enumerate(texts):

        with st.expander(f"Chunk {i+1}"):

            st.write(chunk.page_content)

    # =====================================================
    # OPENAI EMBEDDINGS
    # =====================================================

    st.subheader("Step 3: Generating OpenAI Embeddings")

    embeddings = OpenAIEmbeddings()

    text_embeddings = embeddings.embed_documents(
        [text.page_content for text in texts]
    )

    st.success("Embeddings Generated Successfully")

    st.write("Sample Embedding Vector:")

    st.write(text_embeddings[0][:10])

    # =====================================================
    # FAISS VECTOR STORE
    # =====================================================

    st.subheader("Step 4: Creating FAISS Vector Store")

    faiss_index = FAISS.from_texts(
        [text.page_content for text in texts],
        embeddings
    )

    st.success("FAISS Vector Store Created")

    # =====================================================
    # RETRIEVER
    # =====================================================

    st.subheader("Step 5: Retriever")

    retriever = faiss_index.as_retriever()

    # =====================================================
    # USER QUERY
    # =====================================================

    query = st.text_input(
        "Ask a Question from the Document"
    )

    # =====================================================
    # RETRIEVE DOCUMENTS
    # =====================================================

    if query:

        st.subheader("Retrieved Relevant Documents")

        docs = retriever.get_relevant_documents(query)

        for i, doc in enumerate(docs):

            with st.expander(f"Relevant Document {i+1}"):

                st.write(doc.page_content)

else:

    st.info("Please upload a text file and enter OpenAI API Key")