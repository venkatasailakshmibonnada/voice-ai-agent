from backend.services.booking_service import (
    book_appointment,
    cancel_appointment,
    reschedule_appointment
)

from backend.services.nlp_service import extract_entities

def run_tool(intent, text):

    doctor, time = extract_entities(text)
    user_id = "user1"

    if intent == "book":
        if not doctor or not time:
            return "Please provide doctor and time"
        return book_appointment(user_id, doctor, time)

    if intent == "cancel":
        return cancel_appointment(user_id)

    if intent == "reschedule":
        if not time:
            return "Please provide new time"
        return reschedule_appointment(user_id, time)

    return "Unknown tool"