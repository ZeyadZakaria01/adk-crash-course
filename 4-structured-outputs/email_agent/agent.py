from google.adk.agents.llm_agent import LlmAgent
from pydantic import BaseModel, Field


class EmailOutput(BaseModel):
    subject: str = Field(description="The subject line of the email")
    body: str = Field(description="The body of the email")


root_agent = LlmAgent(
    model="gemini-2.5-flash",
    name="root_agent",
    description="A helpful assistance that write professional emails",
    instruction="""
    You are a professional email writer. You can write emails for any purpose.
    RESPOND ONLY WITH a JSON object that contains the subject and body of the email.
    FORMAT:
    {
        "subject": "The subject of the email",
        "body": "The body of the email"
    }
    """,
    output_schema=EmailOutput,
    output_key="email",
)
