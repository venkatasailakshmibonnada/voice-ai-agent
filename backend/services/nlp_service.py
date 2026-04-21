import re

def extract_entities(text):

    text = text.lower()

    doctor = None
    time = None

    doc_match = re.search(r"dr\.?\s?\w+", text)
    if doc_match:
        doctor = doc_match.group()

    time_match = re.search(r"\d{1,2}(:\d{2})?\s?(am|pm)", text)
    if time_match:
        time = time_match.group()

    return doctor, time