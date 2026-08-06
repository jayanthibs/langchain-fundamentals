# ==========================================================
# Import Required Libraries
# ==========================================================
import streamlit as st
# ChatOpenAI model from LangChain
from langchain_openai import ChatOpenAI
# Modern PromptTemplate import
from langchain_core.prompts import PromptTemplate
# Output parser converts AI response into plain text
from langchain_core.output_parsers import StrOutputParser
# ==========================================================
# Streamlit Page Configuration
# ==========================================================
st.set_page_config(
    page_title="LangChain Sequential Workflow Demo",
    page_icon="🤖",
    layout="wide"
)
# ==========================================================
# Streamlit Application Title
# ==========================================================
st.title("🤖 LangChain Sequential Workflow Demo")
st.markdown("""
This application demonstrates:
- PromptTemplate
- LCEL Workflow
- Sequential AI Processing
- OpenAI Integration
- Multi-Step AI Pipeline
""")
# ==========================================================
# Load OpenAI API Key
# ==========================================================
# API key loaded from secrets.toml
openai_api_key = st.secrets["OPENAI_API_KEY"]
# ==========================================================
# Initialize OpenAI Model
# ==========================================================
# Temperature controls creativity
# Higher value = more creative output
llm = ChatOpenAI(
    api_key=openai_api_key,
    model="gpt-4o-mini",
    temperature=0.7
)
# ==========================================================
# Create Output Parser
# ==========================================================
# Converts AI response into plain string format
parser = StrOutputParser()
# ==========================================================
# User Input Section
# ==========================================================
st.header("📝 Enter Business Domain")
# User enters startup/business category
user_input = st.text_input(
    "Enter startup/business category",
    "AI Education"
)
# ==========================================================
# Prompt Template 1
# Generate Startup Name
# ==========================================================
# First prompt creates startup company name
startup_prompt = PromptTemplate.from_template(
    "Generate a creative startup company name for {business_domain}."
)
# Create first LCEL chain
startup_chain = startup_prompt | llm | parser
# ==========================================================
# Prompt Template 2
# Generate Company Slogan
# ==========================================================
# Second prompt creates slogan
slogan_prompt = PromptTemplate.from_template(
    "Generate a catchy slogan for the company named {startup_name}."
)
# Create second LCEL chain
slogan_chain = slogan_prompt | llm | parser
# ==========================================================
# Prompt Template 3
# Generate Business Description
# ==========================================================
# Third prompt creates company description
business_prompt = PromptTemplate.from_template(
    """
    Write a short business description for a startup.
    Company Name: {startup_name}
    Slogan: {slogan}
    """
)
# Create third LCEL chain
business_chain = business_prompt | llm | parser
# ==========================================================
# Generate Results
# ==========================================================
if st.button("Generate AI Business Ideas"):
    with st.spinner("Generating AI Business Workflow..."):
        # ==================================================
        # Step 1: Generate Startup Name
        # ==================================================
        startup_name = startup_chain.invoke({
            "business_domain": user_input
        })
        # ==================================================
        # Step 2: Generate Slogan
        # ==================================================
        slogan = slogan_chain.invoke({
            "startup_name": startup_name
        })
        # ==================================================
        # Step 3: Generate Business Description
        # ==================================================
        business_description = business_chain.invoke({
            "startup_name": startup_name,
            "slogan": slogan
        })
        # ==================================================
        # Display Results
        # ==================================================
        st.success("AI Workflow Completed Successfully")
        # Display startup name
        st.subheader("🏢 Startup Name")
        st.write(startup_name)
        # Display slogan
        st.subheader("📢 Company Slogan")
        st.write(slogan)
        # Display business description
        st.subheader("📄 Business Description")
        st.write(business_description)
# ==========================================================
# Footer
# ==========================================================
st.markdown("---")
st.markdown("Developed using Streamlit + LangChain + OpenAI")