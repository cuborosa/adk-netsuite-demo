import os
import litellm
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

from .tools import netsuite

# Configure LiteLLM to connect to local Ollama server
# Optionally turn on debugging to see what is being sent and received
# litellm._turn_on_debug() 
llm = LiteLlm(model=os.environ.get('OLLAMA_MODEL'))

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description="A helpful assistant for user questions about business information managed in the company's NetSuite system.",
    instruction="""
        You are a helpful agent who can retrieve information from the user's NetSuite account.
        Use the provided tools to answer the user's questions.
        
        When querying NetSuite:
        - Be specific about what data you're requesting
        - Format responses in a clear, readable way
        - If you're unsure about available data, ask the user for clarification
    """,
    tools=[netsuite.mcp_tool],
)
