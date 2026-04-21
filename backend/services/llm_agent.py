from .booking_service import book_appointment
from .nlp_service import extract_entities


def process_query(text, session=""):
    text = text.lower()

    if "book" in text:
        doctor, time = extract_entities(text)

        if not doctor:
            return "Doctor name missing. Example: Dr Rao"

        if not time:
            return "Time missing. Example: 5pm"

        return book_appointment("user1", doctor, time)

    if "cancel" in text:
        return "Which appointment do you want to cancel?"

    return "I can help with booking appointments only."