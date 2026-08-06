# ==========================================================
# Import Required Libraries
# ==========================================================
import streamlit as st
# OpenAI chat model
from langchain_openai import ChatOpenAI
# Conversation chain
from langchain.chains import ConversationChain
# Memory object
from langchain.memory import ConversationBufferMemory
# ==========================================================
# Streamlit Page Configuration
# ==========================================================
st.set_page_config(
    page_title="LangChain Memory Demo",
    page_icon="🧠",
    layout="wide"
)
# ==========================================================
# Streamlit App Title
# ==========================================================
st.title("🧠 LangChain Memory Demo")
st.markdown("""
This application demonstrates:
- ConversationBufferMemory
- ConversationChain
- AI Chat Memory
- Context Retention
- OpenAI Integration
""")
# ==========================================================
# Load API Key from Streamlit Secrets
# ==========================================================
openai_api_key = st.secrets["OPENAI_API_KEY"]
# ==========================================================
# Initialize Session State
# ==========================================================
# Session state stores data across reruns
if "memory" not in st.session_state:
    # Conversation memory stores chat history
    st.session_state.memory = ConversationBufferMemory()
if "conversation" not in st.session_state:
    # Initialize OpenAI model
    llm = ChatOpenAI(
        api_key=openai_api_key,
        model="gpt-4o-mini",
        temperature=0.7
    )
    # Create conversation chain with memory
    st.session_state.conversation = ConversationChain(
        llm=llm,
        memory=st.session_state.memory,
        verbose=True
    )
if "chat_history" not in st.session_state:
    # Store complete chat history
    st.session_state.chat_history = []
# ==========================================================
# User Input Section
# ==========================================================
st.header("💬 Chat with AI")
# User enters message
user_input = st.text_input(
    "Enter your message",
    placeholder="Ask something..."
)
# ==========================================================
# Send Message Button
# ==========================================================
if st.button("Send"):
    # Check input is not empty
    if user_input:
        # Generate AI response using conversation chain
        response = st.session_state.conversation.predict(
            input=user_input
        )
        # Store user message
        st.session_state.chat_history.append(
            ("User", user_input)
        )
        # Store AI response
        st.session_state.chat_history.append(
            ("AI", response)
        )
# ==========================================================
# Display Chat History
# ==========================================================
st.header("📜 Conversation History")
# Loop through chat history
for role, message in st.session_state.chat_history:
    if role == "User":
        st.markdown("### 👤 User")
        st.write(message)
    else:
        st.markdown("### 🤖 AI")
        st.write(message)
# ==========================================================
# Display Memory Variables
# ==========================================================
st.header("🧠 Stored Memory")
# Display stored memory context
memory_variables = st.session_state.memory.load_memory_variables({})
st.write(memory_variables)
# ==========================================================
# Clear Conversation Button
# ==========================================================
if st.button("Clear Conversation"):
    # Clear memory
    st.session_state.memory.clear()
    # Clear chat history
    st.session_state.chat_history = []
    st.success("Conversation Cleared Successfully")
# ==========================================================
# Footer
# ==========================================================
st.markdown("---")
st.markdown("Developed using Streamlit + LangChain + OpenAI")