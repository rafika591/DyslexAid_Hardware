import whisper

model = whisper.load_model("small")

print("Whisper Loaded")


def recognize(audio_path):

    result = model.transcribe(

        audio_path,

        language="en"

    )

    text = result["text"].strip().lower()

    return text