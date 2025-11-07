import os
from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm

# Configure LiteLLM to connect to local Ollama server
llm = LiteLlm(
    model=os.environ.get('LITELLM_MODEL'),
    api_base=os.environ.get('LITELLM_API_BASE'),
)

root_agent = Agent(
    model=llm,
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction='Answer user questions to the best of your knowledge',
)
