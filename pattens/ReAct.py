import os
from typing import Annotated

# Disable Docker-based code execution.
os.environ["AUTOGEN_USE_DOCKER"] = "False"

from autogen import AssistantAgent, UserProxyAgent, register_function
from autogen.agentchat.contrib.capabilities import teachability
from tavily import TavilyClient

# Set API keys
os.environ["TAVILY_API_KEY"] = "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"  # YOUR Tavily key   # YOUR Google key

# LLM Config for Gemini
llm_config = {
    "model": "gemini-1.5-pro",
    "api_key": "AIzaSyA3UCNHRRgLgOtD6TrPEgtgZaf7znunAaQ",
    "api_type": "google"
}

# Initialize Tavily client
tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# Define search tool
def search_tool(query: Annotated[str, "Web search query"]) -> Annotated[str, "Search results"]:
    return tavily.get_search_context(query=query, search_depth="advanced")

# Register tool inside Autogen
# @register_function
# def search(query: str):
#     return search_tool(query)

# Assistant Agent
assistant = AssistantAgent(
    name="assistant",
    llm_config=llm_config,
    system_message="""You are a helpful AI assistant. Use `search(query)` when external info is required."""
)

# User Agent
user = UserProxyAgent(
    name="user",
    human_input_mode="TERMINATE",
    llm_config=llm_config,
    max_consecutive_auto_reply=1,
    system_message="""Reply Terminate if task has been solved with Full satisfaction Otherwise reply continue,
    or provide the reason why the task is not solved yet"""
)

register_function(
    search_tool,
    caller=assistant,
    executor=user,
    name="search",
    description="web search"
)
# Run demo conversation
# response = user.initiate_chat(
#     assistant,
#     message="Who is the CEO of Google right now?"
# )
task="what is the capital of italy"
user.initiate_chat(assistant,message=task)
reply= user.last_message()

print(reply.get('content'))
 