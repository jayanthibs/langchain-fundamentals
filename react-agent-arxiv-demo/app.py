# ==========================================================
# Import Required Libraries
# ==========================================================
import streamlit as st
# OpenAI LLM
from langchain_openai import OpenAI
# Hub contains agent prompts
from langchain import hub
# Agent Components
from langchain.agents import (
    load_tools,
    AgentExecutor,
    create_react_agent
)
# ==========================================================
# Streamlit Page Configuration
# ==========================================================
st.set_page_config(
    page_title="ReAct Agent Demo",
    page_icon="🤖",
    layout="wide"
)
# ==========================================================
# Title
# ==========================================================
st.title("🤖 LangChain ReAct Agent Demo")
st.markdown("""
This application demonstrates:
- LangChain ReAct Agent
- Tool Usage
- AI Reasoning
- arXiv Search Tool
- OpenAI Integration
""")
# ==========================================================
# Load OpenAI API Key
# ==========================================================
# Store API key inside:
# .streamlit/secrets.toml
# OPENAI_API_KEY="your_api_key"
api_key = st.secrets["OPENAI_API_KEY"]
# ==========================================================
# Initialize LLM
# ==========================================================
# Temperature = 0
# Gives deterministic responses
llm = OpenAI(
    api_key=api_key,
    temperature=0.0
)
# ==========================================================
# Load ReAct Prompt
# ==========================================================
# This prompt teaches the model
# how to reason and use tools
agent_prompt = hub.pull("hwchase17/react")
# ==========================================================
# Load Tools
# ==========================================================
# arxiv tool allows searching
# scientific research papers
tools = load_tools(
    ["arxiv"],
    llm=llm
)
# ==========================================================
# Create ReAct Agent
# ==========================================================
agent = create_react_agent(
    llm=llm,
    tools=tools,
    prompt=agent_prompt
)
# ==========================================================
# Create Agent Executor
# ==========================================================
# AgentExecutor manages:
# Tool execution
# Reasoning loop
# Final response
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    verbose=True,
    handle_parsing_errors=True
)
# ==========================================================
# User Input
# ==========================================================
st.header("💬 Ask Research Questions")
query = st.text_area(
    "Enter your query",
    placeholder="""
Examples:
Find papers on Generative AI
Find papers on Agentic AI
Latest research on Large Language Models
Recent work on Retrieval Augmented Generation
"""
)
# ==========================================================
# Execute Agent
# ==========================================================
if st.button("Run Agent"):
    if query:
        with st.spinner("Searching Research Papers..."):
            try:
                # Agent Invocation
                result = agent_executor.invoke(
                    {
                        "input": query
                    }
                )
                st.success("Execution Completed")
                st.subheader("🤖 Agent Response")
                st.write(result["output"])
            except Exception as e:
                st.error(f"Error: {e}")
# ==========================================================
# Sample Queries
# ==========================================================
st.header("📝 Example Queries")
st.code("""
Find papers on Generative AI
Find papers on Multi-Agent Systems
Find papers on Agentic AI
Latest papers on Prompt Engineering
Research papers on LLM Fine Tuning
""")
# ==========================================================
# Footer
# ==========================================================
st.markdown("---")
st.markdown(
    "Developed using Streamlit + LangChain + OpenAI"
)