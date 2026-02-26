import whisper
import os

model = whisper.load_model("base")

def transcribe_audio(audio_path):

    if not os.path.exists(audio_path):
        raise FileNotFoundError(f"File not found: {audio_path}")

    print(f"Transcribing: {audio_path}")

    result = model.transcribe(audio_path)

    return result["text"]