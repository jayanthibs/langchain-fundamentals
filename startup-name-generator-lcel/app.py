#Simple Chain Example: AI Startup Name Generator
import streamlit as st
from langchain_openai import OpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser

# ==========================================================
# Streamlit Page Configuration
# ==========================================================
st.set_page_config(
    page_title="Startup Name Generator",
    page_icon="🚀",
    layout="centered"
)
# ==========================================================
# Streamlit Application Title
# ==========================================================
st.title("🚀 AI Startup Name Generator")
st.markdown("""
This application demonstrates:
- LangChain LLMChain
- PromptTemplate
- OpenAI Integration
- AI Startup Name Generation
""")
# ==========================================================
# OpenAI API Key
# ==========================================================
# Get API key from Streamlit secrets
# Create .streamlit/secrets.toml file
openai_api_key = st.secrets["OPENAI_API_KEY"]
# ==========================================================
# User Input Section
# ==========================================================
st.header("📝 Enter Business Domain")
# User enters startup/business idea
product = st.text_input(
    "Enter startup category",
    placeholder="Example: sustainable energy solutions"
)
# ==========================================================
# Create Prompt Template
# ==========================================================
# PromptTemplate helps create dynamic prompts
# {product} acts like a placeholder
# User input will replace {product}
prompt = PromptTemplate.from_template(
    "What would be an innovative name for a startup focusing on {product}?"
)
# ==========================================================
# Initialize OpenAI Model
# ==========================================================
# OpenAI model object creation
# temperature controls creativity
# Low temperature = more accurate
# High temperature = more creative
llm = OpenAI(
    api_key=openai_api_key,
    temperature=0.7
)
# ==========================================================
# Output Parser
# ==========================================================
# StrOutputParser converts model response
# into plain readable text format

parser = StrOutputParser()
# ==========================================================
# Create LCEL Chain
# ==========================================================
# LCEL = LangChain Expression Language
# Here we combine:
#
# Prompt → LLM → Output Parser
#
# Workflow:
#
# User Input
#      ↓
# Prompt Template
#      ↓
# OpenAI Model
#      ↓
# Output Parser
#      ↓
# Final Response
chain = prompt | llm | parser
# ==========================================================
# Generate Startup Name
# ==========================================================
# When user clicks button
if st.button("Generate Startup Name"):
    # Check user entered input
    if product:
        # Display loading spinner
        with st.spinner("Generating startup name..."):
            # Invoke chain
            # {product: product}
            # replaces placeholder with user input
            result = chain.invoke({
                "product": product
            })
            # Success message
            st.success("Generated Successfully")
            # Display heading
            st.subheader("🚀 Suggested Startup Name")
            # Display AI-generated output
            st.write(result)