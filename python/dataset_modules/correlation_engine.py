import numpy as np


class CorrelationEngine:

    def __init__(self):

        pass

    # ------------------------------------------
    # Apply Behaviour Rules
    # ------------------------------------------

    def apply(self, row):

        # ----------------------------------
        # Speech Accuracy ↔ Speech WER
        # ----------------------------------

        if "Speech_Accuracy" in row and "Speech_WER" in row:

            row["Speech_WER"] = max(
                0.0,
                (100 - row["Speech_Accuracy"]) / 100
            )

        # ----------------------------------
        # Handwriting Accuracy ↔ Handwriting WER
        # ----------------------------------

        if "Handwriting_Accuracy" in row and "Handwriting_WER" in row:

            row["Handwriting_WER"] = max(
                0.0,
                (100 - row["Handwriting_Accuracy"]) / 100
            )

        # ----------------------------------
        # Audio Peak ≥ Audio Average
        # ----------------------------------

        if "Audio_Peak" in row and "Audio_Average" in row:

            if row["Audio_Average"] > row["Audio_Peak"]:

                row["Audio_Average"] = row["Audio_Peak"] * 0.8

        # ----------------------------------
        # Reading Delay
        # ----------------------------------

        if "Reading_Delay_ms" in row:

            row["Reading_Delay_ms"] = max(

                0,

                row["Reading_Delay_ms"]

            )

        # ----------------------------------
        # Voice Duration
        # ----------------------------------

        if "Voice_Duration_ms" in row:

            row["Voice_Duration_ms"] = np.clip(

                row["Voice_Duration_ms"],

                500,

                25000

            )

        return row