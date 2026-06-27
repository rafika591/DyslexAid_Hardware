class SessionManager:
    
    def __init__(self):

        self.reset()

    def reset(self):

        self.data = {

            "speech_text": "",
            "speech_accuracy": 0,
            "speech_wer": 0,

            "handwriting_text": "",
            "handwriting_accuracy": 0,
            "handwriting_wer": 0,

            "reading_delay": 0,
            "voice_duration": 0,

            "audio_peak": 0,
            "audio_average": 0,

            "writing_duration": 0,
            "touch_count": 0,
            "stroke_count": 0,

        }