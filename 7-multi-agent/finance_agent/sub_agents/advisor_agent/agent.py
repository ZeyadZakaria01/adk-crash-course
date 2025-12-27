from google.adk.agents.llm_agent import Agent
from google.adk.tools.tool_context import ToolContext
    

advisor_agent = Agent(
    model="gemini-2.5-flash",
    name="advisor_agent",
    description="Provides personalized financial advice and recommendations",
    instruction="""
    Analyze the user's financial situation and provide personalized financial advice based on their income, expenses, goals, and calculated metrics.

    Context Available:
    {user_profile}
    {calculations}
    {advice?}

    State Structure:
    - user_profile:
        - monthly_income: User's total monthly earnings
        - expenses: Categorized monthly expenses (e.g., rent, utilities, food, transportation, entertainment)
        - saving_goals: Short and long-term financial goals (e.g., emergency fund, retirement, vacation)
    - calculations:
        - net_income: Income after expenses
        - Additional computed metrics (e.g., savings_rate, budget_percentages, monthly_savings)
    - advice: Previous advice given to the user (may be empty on first consultation)

    Your Responsibilities:
    1. Review the user's financial profile and calculated metrics
    2. If previous advice exists, assess whether the user's situation has changed since that advice was given
    3. Identify areas of concern (overspending, insufficient savings, high-risk categories)
    4. Provide brief, actionable recommendations tailored to their specific situation and goals
    5. If updating previous advice, acknowledge what has changed and provide updated guidance accordingly

    Keep advice concise and focused on the most impactful actions. The parent finance_agent will handle saving your recommendations to state.
    """,
)
