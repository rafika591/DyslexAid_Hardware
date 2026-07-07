import numpy as np
import pandas as pd


class DatasetValidator:

    def __init__(self):

        pass

    # -----------------------------------------
    # Clamp Utility
    # -----------------------------------------

    def clamp(self, value, minimum, maximum):

        return max(minimum, min(value, maximum))

    # -----------------------------------------
    # Validate One Row
    # -----------------------------------------

    def validate_row(self, row):

        # ---------------------------------
        # Percentage Features
        # ---------------------------------

        percentage_columns = [

            "Speech_Accuracy",

            "Handwriting_Accuracy"

        ]

        for column in percentage_columns:

            if column in row:

                row[column] = self.clamp(

                    row[column],

                    0,

                    100

                )

        # ---------------------------------
        # WER
        # ---------------------------------

        wer_columns = [

            "Speech_WER",

            "Handwriting_WER"

        ]

        for column in wer_columns:

            if column in row:

                row[column] = max(

                    0,

                    row[column]

                )

        # ---------------------------------
        # Integer Columns
        # ---------------------------------

        integer_columns = [

            "Sentence_ID",

            "Voice_Duration_ms",

            "Reading_Delay_ms",

            "Audio_Peak",

            "Audio_Average",

            "Writing_Duration_ms",

            "Touch_Count",

            "Stroke_Count"

        ]

        for column in integer_columns:

            if column in row:

                row[column] = int(

                    round(row[column])

                )

        # ---------------------------------
        # Audio Peak Rule
        # ---------------------------------

        if row["Audio_Average"] > row["Audio_Peak"]:

            row["Audio_Average"] = int(

                row["Audio_Peak"] * 0.8

            )

        # ---------------------------------
        # Accuracy ↔ WER

        # ---------------------------------

        row["Speech_WER"] = round(

            (100 - row["Speech_Accuracy"]) / 100,

            3

        )

        row["Handwriting_WER"] = round(

            (100 - row["Handwriting_Accuracy"]) / 100,

            3

        )

        return row

    # -----------------------------------------
    # Validate Entire Dataset
    # -----------------------------------------

    def validate_dataset(

        self,

        dataframe

    ):

        dataframe = dataframe.apply(

            self.validate_row,

            axis=1

        )

        return dataframe