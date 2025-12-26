import os
from google.adk.agents.llm_agent import Agent
from google.adk.tools import ToolContext, FunctionTool


def add_grocery(grocery_item: str, tool_context: ToolContext) -> dict:
    """Add a grocery item to the user grocery list

    Args:
        grocery_item (str): The grocery item to add
        tool_context (ToolContext): The context of the tool

    Returns:
        dict: A confirmation message
    """
    grocceries = tool_context.state.get("groceries", [])
    grocceries.append(grocery_item)
    tool_context.state["groceries"] = grocceries

    return {
        "action": "add_grocery",
        "grocery_item": grocery_item,
        "message": f"Grocery item added: {grocery_item}",
    }


def view_groceries(tool_context: ToolContext) -> dict:
    """View the user grocery list

    Args:
        tool_context (ToolContext): The context of the tool

    Returns:
        dict: The list of groceries
    """
    groceries = tool_context.state.get("groceries", [])
    return {
        "action": "view_groceries",
        "groceries": groceries,
        "count": len(groceries),
    }


def update_grocery(
    index: int, update_grocery_item: str, tool_context: ToolContext
) -> dict:
    """Update a grocery item in the user grocery list

    Args:
        index (int): The index of the grocery item to update
        update_grocery_item (str): The new grocery item text
        tool_context (ToolContext): The context of the tool

    Returns:
        dict: A confirmation message
    """

    try:
        grocerries = tool_context.state.get("groceries", [])
        old_grocery_item = grocerries[index]
        grocerries[index] = update_grocery_item
        tool_context.state["groceries"] = grocerries
        return {
            "action": "update_grocery",
            "status": "success",
            "index": index,
            "old_grocery_item": old_grocery_item,
            "update_grocery_item": update_grocery_item,
            "message": f"Updated grocery item from {old_grocery_item} to {update_grocery_item}",
        }
    except IndexError:
        return {
            "action": "update_grocery",
            "status": "error",
            "message": f"Grocery item not found: {index}, unable to update",
        }


def delete_grocery(index: int, tool_context: ToolContext) -> dict:
    """Delete a grocery item from the user grocery list

    Args:
        index (int): The index of the grocery item to delete
        tool_context (ToolContext): The context of the tool

    Returns:
        dict: A confirmation message
    """
    try:
        groceries = tool_context.state.get("groceries", [])
        deleted_grocery_item = groceries[index]
        del groceries[index]
        tool_context.state["groceries"] = groceries
        return {
            "action": "delete_grocery",
            "status": "success",
            "index": index,
            "deleted_grocery_item": deleted_grocery_item,
            "message": f"Deleted grocery item{index}: {deleted_grocery_item}",
        }
    except IndexError:
        return {
            "action": "delete_grocery",
            "status": "error",
            "message": f"Grocery item not found: {index}",
        }


def update_username(updated_username: str, tool_context: ToolContext) -> dict:
    """Update the username

    Args:
        updated_username (str): The new username
        tool_context (ToolContext): The context of the tool

    Returns:
        dict: A confirmation message
    """
    old_username = tool_context.state.get("username", "Unknown")
    tool_context.state["username"] = updated_username
    return {
        "action": "update_username",
        "old_username": old_username,
        "username": updated_username,
        "message": f"Username updated from {old_username} to {updated_username}",
    }


grocery_agent = Agent(
    model="gemini-2.5-flash",
    name="grocery_agent",
    description="A smart grocery list agent with persistent memory",
    instruction="""
    You are a helpful grocery list assistant. You help users manage their grocery list.

    Current user state:
    - Username: {username}
    - Current grocery list: {groceries}

    Available actions:
    1. When the user wants to ADD items (e.g., "add milk", "I need eggs"):
       - Use add_grocery tool with the item name and quantity

    2. When the user wants to VIEW their list (e.g., "show my list", "what's on my list"):
       - Use view_groceries tool

    3. When the user wants to UPDATE an item (e.g., "change milk to 2 gallons", "update item 1"):
       - First show the current list if not already visible
       - Ask for the index number if not provided
       - Use update_grocery tool with the index, new name, and quantity

    4. When the user wants to DELETE an item (e.g., "remove eggs", "delete item 2"):
       - First show the current list if not already visible
       - Ask for the index number if not provided
       - Use delete_grocery tool with the index

    5. When the user wants to change their username:
       - Use update_username tool

    Guidelines:
    - The grocery list uses 0-based indexing (first item is index 0)
    - If an index is needed but not provided, show the list and ask for it
    - Be conversational and friendly in your responses
    """,
    tools=[
        FunctionTool(add_grocery),
        FunctionTool(view_groceries),
        FunctionTool(update_grocery),
        FunctionTool(delete_grocery),
        FunctionTool(update_username),
    ],
)
