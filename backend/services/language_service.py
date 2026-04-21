from langdetect import detect

def detect_language(text):
    lang = detect(text)

    if lang == "hi":
        return "hindi"
    elif lang == "ta":
        return "tamil"
    else:
        return "english"