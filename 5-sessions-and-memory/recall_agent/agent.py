from google.adk.agents.llm_agent import Agent
from google.adk.tools.load_memory_tool import load_memory_tool

recall_agent = Agent(
    model="gemini-2.5-flash",
    name="recall_agent",
    instruction="""
    Answer the user's question. Use the 'load_memory_tool' tool
    if the answer might be in past conversations.
    """,
    tools=[load_memory_tool],
)
