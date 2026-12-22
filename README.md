# Google ADK Examples

Seven small Python projects I built while learning Google's [Agent Development Kit](https://google.github.io/adk-docs/) (ADK), a framework for building AI agents. They follow [bhancockio's ADK crash course](https://github.com/bhancockio/agent-development-kit-crash-course) and Google's own tutorials.

## Examples

1. **Basic agent:** greets you by name.
2. **Tool agent:** calls a Python function to tell you the time.
3. **LiteLLM agent:** tells jokes using a Hugging Face model instead of Gemini.
4. **Structured outputs:** writes an email and returns it as a subject and a body.
5. **Sessions and memory:** one agent writes a story, and another remembers it in a new session.
6. **Persistent storage:** keeps your grocery list in a SQLite database.
7. **Multi-agent:** plans your finances with a team of agents for advice, calculations and reports.

## Setup

You need Python 3.12 or later, [uv](https://docs.astral.sh/uv/) and a free [Gemini API key](https://aistudio.google.com/apikey).

```bash
git clone https://github.com/ZeyadZakaria01/adk-crash-course.git
cd adk-crash-course
uv sync
source .venv/bin/activate
```

Create a file named `.env` in this folder:

```ini
GOOGLE_API_KEY=your-gemini-key
HUGGINGFACE_API_KEY=your-hugging-face-token
```

Only example 3 needs the Hugging Face token.

## Run

Examples 1 to 4 open a chat in the terminal:

```bash
adk run 1-basic-agent/greeting_agent
adk run 2-tool-agent/time_agent
adk run 3-litellm-agent/joker_agent
adk run 4-structured-outputs/email_agent
```

Examples 5 to 7 are Python scripts:

```bash
python 5-sessions-and-memory/run_scenario.py
python 6-persistent-storage/main.py
python 7-multi-agent/main.py
```

Type `exit` to end a chat. If example 3 says its model is not available, choose another one in `3-litellm-agent/joker_agent/agent.py`.
