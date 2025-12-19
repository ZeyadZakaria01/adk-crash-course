from google.adk.agents.llm_agent import Agent

story_agent = Agent(
    model="gemini-2.5-flash",
    name="story_agent",
    instruction="Write a fictional story about {topic}.",
)
