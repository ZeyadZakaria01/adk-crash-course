from google.adk.agents.llm_agent import Agent
from google.adk.models.lite_llm import LiteLlm
import os

model = LiteLlm(
    model="huggingface/allenai/Olmo-3-7B-Instruct",
    api_key=os.environ["HUGGINGFACE_API_KEY"],
)

root_agent = Agent(
    model=model,
    name="root_agent",
    description="Joker agent",
    instruction="You are helpful assistant that can tell jokes",
)
