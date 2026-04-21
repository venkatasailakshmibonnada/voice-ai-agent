from backend.services.booking_service import (
    book_appointment,
    cancel_appointment,
    reschedule_appointment
)
from backend.services.nlp_service import extract_entities


def route_intent(text):

    text = text.lower()

    if "book" in text:
        return "BOOK"

    if "cancel" in text:
        return "CANCEL"

    if "reschedule" in text:
        return "RESCHEDULE"

    return "UNKNOWN"


def execute_tool(intent, text):

    doctor, time = extract_entities(text)

    user_id = "user1"

    if intent == "BOOK":
        if not doctor or not time:
            return "Please provide doctor and time"
        return book_appointment(user_id, doctor, time)

    if intent == "CANCEL":
        return cancel_appointment(user_id)

    if intent == "RESCHEDULE":
        if not time:
            return "Please provide new time"
        return reschedule_appointment(user_id, time)

    return "Need more information"