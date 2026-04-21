def detect_language(text):
    if "है" in text:
        return "Hindi"
    elif "வணக்கம்" in text:
        return "Tamil"
    return "English"