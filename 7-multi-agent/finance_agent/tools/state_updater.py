"""Tool for updating the finance agent's session state."""

from typing import Optional, Dict, List, Any
from google.adk.tools import ToolContext


def update_user_profile(
    tool_context: ToolContext,
    monthly_income: Optional[float] = None,
    expenses: Optional[Dict[str, Any]] = None,
    saving_goals: Optional[List[str]] = None,
) -> dict:
    """
    Update the user's financial profile in the session state.

    Args:
        tool_context: The tool context providing access to session state
        monthly_income: User's total monthly income
        expenses: Dictionary of expense categories and amounts (e.g., {"rent": 2000, "food": 3000})
        saving_goals: List of saving goals

    Returns:
        Confirmation message with updated fields
    """
    # Get current user_profile from state or initialize it
    user_profile = tool_context.state.get("user_profile", {
        "monthly_income": None,
        "expenses": {},
        "saving_goals": []
    })

    updates = []

    if monthly_income is not None:
        user_profile["monthly_income"] = monthly_income
        updates.append(f"monthly_income: {monthly_income}")

    if expenses is not None:
        # Merge expenses (update existing or add new)
        current_expenses = user_profile.get("expenses", {})
        current_expenses.update(expenses)
        user_profile["expenses"] = current_expenses
        updates.append(f"expenses: {expenses}")

    if saving_goals is not None:
        user_profile["saving_goals"] = saving_goals
        updates.append(f"saving_goals: {saving_goals}")

    # Update the state
    tool_context.state["user_profile"] = user_profile

    return {
        "action": "update_user_profile",
        "status": "success",
        "updates": updates,
        "message": f"Updated user profile - {', '.join(updates)}",
    }


def update_calculations(tool_context: ToolContext, calculations: Dict[str, Any]) -> dict:
    """
    Update financial calculations in the session state.

    Args:
        tool_context: The tool context providing access to session state
        calculations: Dictionary of calculated financial metrics

    Returns:
        Confirmation message
    """
    tool_context.state["calculations"] = calculations

    return {
        "action": "update_calculations",
        "status": "success",
        "calculations": calculations,
        "message": f"Updated calculations: {calculations}",
    }


def update_advice(tool_context: ToolContext, advice: str) -> dict:
    """
    Update financial advice in the session state.

    Args:
        tool_context: The tool context providing access to session state
        advice: Financial advice from the advisor agent

    Returns:
        Confirmation message
    """
    tool_context.state["advice"] = advice

    return {
        "action": "update_advice",
        "status": "success",
        "advice": advice,
        "message": f"Updated advice: {advice}",
    }
