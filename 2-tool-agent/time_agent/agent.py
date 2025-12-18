from google.adk.agents.llm_agent import Agent
import datetime


def get_current_time() -> dict:
    "Returns the current time"
    return {"status": "success", "current_time": datetime.datetime.now()}


root_agent = Agent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="Tells the current time",
    instruction="You are a helpful assistance that tells the current time",
    tools=[get_current_time],
)
