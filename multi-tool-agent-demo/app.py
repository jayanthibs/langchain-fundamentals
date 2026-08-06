# ==========================================================
# Import Required Libraries
# ==========================================================
import streamlit as st
# OpenAI chat model
from langchain_openai import ChatOpenAI
# Agent initialization
from langchain.agents import initialize_agent
from langchain.agents import AgentType

#Tool wrapper
from langchain.tools import Tool 
import wikipediaapi

# Python expression evaluator
from langchain_experimental.tools.python.tool import PythonREPLTool

# # Wikipedia API wrapper
# from langchain_community.utilities import WikipediaAPIWrapper

# from langchain_community.tools import WikipediaQueryRun
import traceback

# ==========================================================
# Streamlit Page Configuration
# ==========================================================
st.set_page_config(
    page_title="LangChain Agents Demo",
    page_icon="🤖",
    layout="wide"
)
# ==========================================================
# Streamlit App Title
# ==========================================================
st.title("🤖 LangChain Agents Demo")
st.markdown("""
This application demonstrates:
- LangChain Agents
- Tool Usage
- AI Decision Making
- Python Tool
- Wikipedia Tool
- OpenAI Integration
""")
# ==========================================================
# Load OpenAI API Key
# ==========================================================
openai_api_key = st.secrets["OPENAI_API_KEY"]
# ==========================================================
# Initialize OpenAI Model
# ==========================================================
# Temperature controls creativity
llm = ChatOpenAI(
    api_key=openai_api_key,
    model="gpt-4o-mini",
    temperature=0
)
# ==========================================================
# Create Python Tool
# ==========================================================
# PythonREPLTool executes Python code
python_tool = PythonREPLTool()
# ==========================================================
# Create Wikipedia Tool
# ==========================================================
# Wikipedia wrapper fetches information
# wikipedia = WikipediaAPIWrapper()


# Create custom Wikipedia tool
# wiki_tool = Tool(
#     name="Wikipedia",
#     func=wikipedia.run,
#     description="Useful for searching general knowledge topics"
# )

# wiki_tool = WikipediaQueryRun(
#     api_wrapper=wikipedia
# )

wiki = wikipediaapi.Wikipedia(
    user_agent="LangChain-Agent-Demo/1.0",
    language="en"
)


def search_wikipedia(query):
    page = wiki.page(query)

    if page.exists():
        return page.summary[:2000]

    return "No Wikipedia page found."


wiki_tool = Tool(
    name="Wikipedia",
    func=search_wikipedia,
    description="Useful for getting information about people, places, history, and general knowledge."
)
# ==========================================================
# Create Tool List
# ==========================================================
# Agent chooses tools automatically
tools = [
    python_tool,
    wiki_tool
]
# ==========================================================
# Initialize Agent
# ==========================================================
# Agent uses tools dynamically
agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
    handle_parsing_errors=True
)
# ==========================================================
# User Input Section
# ==========================================================
st.header("💬 Ask Anything")
# User question input
user_query = st.text_area(
    "Enter your query",
    placeholder="Example: What is the square root of 256?"
)
# ==========================================================
# Run Agent
# ==========================================================
if st.button("Run Agent"):
    if user_query:
        with st.spinner("Agent is thinking..."):
            try:
                response = agent.invoke(
                    {"input": user_query}
                )
                st.success("Agent Execution Completed")
                st.write(response["output"])

            # except Exception as e:
            #     st.error(f"Error: {e}")
            
            except Exception:
                st.error(traceback.format_exc())
                # response = llm.invoke(user_query)
                # st.write(response.content)
                
# ==========================================================
# Example Queries
# ==========================================================
st.header("📝 Example Queries")
st.markdown("""
Try asking:
```text
What is 45 multiplied by 89?
Who is Elon Musk?
Calculate square root of 625
Explain Artificial Intelligence
What is the population of India?
""")
#==========================================================
#Footer
#==========================================================
st.markdown("---") 
st.markdown("Developed using Streamlit + LangChain + OpenAI")