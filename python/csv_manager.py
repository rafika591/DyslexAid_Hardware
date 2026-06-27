import csv
import os
from datetime import datetime


class CSVManager:

    def __init__(self):

        os.makedirs(
            "dataset",
            exist_ok=True
        )

        self.filename = "dataset/assessment.csv"

        if not os.path.exists(self.filename):

            with open(
                self.filename,
                "w",
                newline="",
                encoding="utf-8"
            ) as file:

                writer = csv.writer(file)

                writer.writerow([

                    "Session_ID",

                    "User_ID",

                    "Sentence_ID",

                    "Target_Text",

                    "Speech_Text",

                    "Speech_Accuracy",

                    "Speech_WER",

                    "Voice_Duration_ms",

                    "Reading_Delay_ms",

                    "Audio_Peak",

                    "Audio_Average",

                    "Handwriting_Text",

                    "Handwriting_Accuracy",

                    "Handwriting_WER",

                    "Writing_Duration_ms",

                    "Touch_Count",

                    "Stroke_Count",

                    "Timestamp"

                ])

    # --------------------------------------------------
    # Append New Assessment Row
    # --------------------------------------------------

    def append(
        self,
        session_id,
        user_id,
        sentence_id,
        target_text,
        speech_text,
        speech_accuracy,
        speech_wer,
        voice_duration,
        reading_delay,
        audio_peak,
        audio_average,
        handwriting_text,
        handwriting_accuracy,
        handwriting_wer,
        writing_duration,
        touch_count,
        stroke_count,
    ):

        with open(
            self.filename,
            "a",
            newline="",
            encoding="utf-8",
        ) as file:

            writer = csv.writer(file)

            writer.writerow([

                session_id,

                user_id,

                sentence_id,

                target_text,

                speech_text,

                round(speech_accuracy, 2),

                round(speech_wer, 3),

                voice_duration,

                reading_delay,

                audio_peak,

                audio_average,

                handwriting_text,

                round(handwriting_accuracy, 2),

                round(handwriting_wer, 3),

                writing_duration,

                touch_count,

                stroke_count,

                datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                )

            ])