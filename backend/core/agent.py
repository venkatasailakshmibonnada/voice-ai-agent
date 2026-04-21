from backend.core.tools import run_tool
from backend.core.memory import get_memory, save_memory

def agent(text, user_id="user1"):

    history = get_memory(user_id)

    text = text.lower()

    if "book" in text:
        result = run_tool("book", text)

    elif "cancel" in text:
        result = run_tool("cancel", text)

    elif "reschedule" in text:
        result = run_tool("reschedule", text)

    else:
        result = "I can help with booking, cancellation, or rescheduling appointments"

    save_memory(user_id, text)

    return result