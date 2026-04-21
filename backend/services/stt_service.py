from faster_whisper import WhisperModel
import tempfile

model = WhisperModel("tiny", compute_type="int8")

def speech_to_text(file):

    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(file.read())
        path = tmp.name

    segments, _ = model.transcribe(path)

    text = ""
    for s in segments:
        text += s.text + " "

    return text.strip()