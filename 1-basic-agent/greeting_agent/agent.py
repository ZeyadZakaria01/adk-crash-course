from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="Greeting agent",
    instruction="""
    Tou are a helpful assistance that greets the user warmly and welcome them.
    Ask for the user's name and greet them by name
    """,
)
