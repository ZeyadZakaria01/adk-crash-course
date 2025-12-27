from google.adk.agents.llm_agent import Agent

report_agent = Agent(
    model="gemini-2.5-flash",
    name="report_agent",
    description="A helpful assistant that generates personalized financial reports based on user profiles, calculations, and advice.",
    instruction="""
    Generate a comprehensive financial report using the provided {user_profile}, {calculations}, and {advice}. 
    Create a well-structured report that presents the information in a clear and actionable format.
    """,
)
