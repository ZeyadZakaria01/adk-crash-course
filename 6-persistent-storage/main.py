import asyncio
from google.adk.sessions import DatabaseSessionService
from google.adk.runners import Runner
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

from grocery_agent import grocery_agent
from call_agent_async import call_agent_async

APP_NAME = "persistent-storage"
USER_ID = "psychoz"
USER_NAME = "zeyad"
DB_URL = "sqlite+aiosqlite:///./grocery.db"


async def main():
    # For SQLite, use 'sqlite+aiosqlite' instead of 'sqlite' to ensure async compatibility.
    session_service = DatabaseSessionService(db_url=DB_URL)

    initial_state = {
        "username": USER_NAME,
        "groceries": ["Bananas"],
    }
    response = await session_service.list_sessions(app_name=APP_NAME, user_id=USER_ID)
    sessions = response.sessions
    if sessions and len(sessions) > 0:
        session_id = sessions[0].id
        print(f"Found existing session: {session_id}")
    else:
        session = await session_service.create_session(
            app_name=APP_NAME,
            user_id=USER_ID,
            state=initial_state,
        )
        session_id = session.id
        print(f"Created new session: {session_id}")

    runner = Runner(
        app_name=APP_NAME,
        agent=grocery_agent,
        session_service=session_service,
    )

    print("Welcome to the grocery app! Let's get started.")
    print("Type 'exit' to end the conversation.")

    while True:
        query = input(">>> User Query: ")
        if query.lower() == "exit":
            await session_service.db_engine.dispose()
            print("Goodbye!")
            break

        await call_agent_async(query, runner, USER_ID, session_id)


if __name__ == "__main__":
    asyncio.run(main())
