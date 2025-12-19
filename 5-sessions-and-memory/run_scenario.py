import asyncio
from google.adk.sessions import InMemorySessionService, Session
from google.adk.memory import InMemoryMemoryService
from google.adk.runners import Runner
from google.genai.types import Content, Part
from dotenv import load_dotenv


from story_agent import story_agent
from recall_agent import recall_agent

load_dotenv()  # Load environment variables from .env file

APP_NAME = "session-and-memory"
USER_ID = "psychoz"


async def run_scenario():
    session_service = InMemorySessionService()
    memory_service = InMemoryMemoryService()

    print("--- Turn 1: Story and Info Capture ---")
    # Create a new runner
    runner1 = Runner(
        agent=story_agent,
        app_name=APP_NAME,
        session_service=session_service,
    )
    # Create a new session
    await runner1.session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id="session1",
        state={"topic": "Cats"},
    )
    # Prepare user input
    user_input1 = Content(
        parts=[Part(text="Write me a very short and brief fictional story")],
        role="user",
    )
    # Run the agent
    async for event in runner1.run_async(
        user_id=USER_ID,
        session_id="session1",
        new_message=user_input1,
    ):
        if event.is_final_response() and event.content and event.content.parts:
            print(event.content.parts[0].text)
    # Get the completed session
    session1 = await runner1.session_service.get_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id="session1",
    )
    # Add this session's content to the Memory Service
    print("--- Adding session to memory service ---")
    await memory_service.add_session_to_memory(session1)
    print("Session added to memory")

    print("--- Turn 2: Recalling information ---")
    # Create a new runner
    runner2 = Runner(
        agent=recall_agent,
        app_name=APP_NAME,
        session_service=session_service,
        memory_service=memory_service,
    )
    # Create a new session
    await runner2.session_service.create_session(
        app_name=APP_NAME,
        user_id=USER_ID,
        session_id="session2",
    )
    # Prepare user input
    user_input2 = Content(
        parts=[Part(text="What was the topic of the story?")],
        role="user",
    )
    # Run the agent
    async for event in runner2.run_async(
        user_id=USER_ID,
        session_id="session2",
        new_message=user_input2,
    ):
        if event.is_final_response() and event.content and event.content.parts:
            print(event.content.parts[0].text)


asyncio.run(run_scenario())
