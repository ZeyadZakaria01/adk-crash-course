from google.adk.agents.llm_agent import Agent
from google.adk.code_executors import BuiltInCodeExecutor


calculator_agent = Agent(
    model="gemini-2.5-flash",
    name="calculator_agent",
    code_executor=BuiltInCodeExecutor(),
    description="Performs financial calculations and mathematical operations for the finance agent",
    instruction="""
    Execute mathematical computations for financial planning including net income calculations, savings rates, budget percentages, and other numerical analysis required by the finance agent.

    IMPORTANT: After performing calculations, you MUST save the results to state under the 'calculations' key using the following structure:
    - calculations:
        - net_income: Income after expenses
        - Additional computed metrics as needed (e.g., savings_rate, budget_percentages, monthly_savings, etc.)

    Always persist your calculation results to state so they can be accessed by other agents in the workflow.""",
)
