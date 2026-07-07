import random
import pandas as pd
import numpy as np


class RawMutationEngine:

    def __init__(self, dataframe):

        self.df = dataframe

    # -----------------------------------------
    # Select Random Seed Row
    # -----------------------------------------

    def choose_seed(self):

        return self.df.sample(1).iloc[0].copy()

    # -----------------------------------------
    # Percentage Mutation
    # -----------------------------------------

    def mutate_percentage(self, value):

        value += np.random.normal(0, 4)

        return max(0, min(100, value))

    # -----------------------------------------
    # Duration Mutation
    # -----------------------------------------

    def mutate_duration(self, value):

        value += np.random.normal(0, value * 0.08)

        return max(200, value)

    # -----------------------------------------
    # Count Mutation
    # -----------------------------------------

    def mutate_count(self, value):

        value += np.random.randint(-3, 4)

        return max(1, int(round(value)))

    # -----------------------------------------
    # Audio Mutation
    # -----------------------------------------

    def mutate_audio(self, value):

        value += np.random.normal(0, 80)

        return max(0, int(round(value)))

    # -----------------------------------------
    # WER
    # -----------------------------------------

    def calculate_wer(self, accuracy):

        return round((100 - accuracy) / 100, 3)

    # -----------------------------------------
    # Mutate Row
    # -----------------------------------------

    def mutate_row(self, row):

        # Speech

        row["Speech_Accuracy"] = self.mutate_percentage(

            row["Speech_Accuracy"]

        )

        row["Speech_WER"] = self.calculate_wer(

            row["Speech_Accuracy"]

        )

        # Handwriting

        row["Handwriting_Accuracy"] = self.mutate_percentage(

            row["Handwriting_Accuracy"]

        )

        row["Handwriting_WER"] = self.calculate_wer(

            row["Handwriting_Accuracy"]

        )

        # Timing

        row["Voice_Duration_ms"] = self.mutate_duration(

            row["Voice_Duration_ms"]

        )

        row["Reading_Delay_ms"] = self.mutate_duration(

            row["Reading_Delay_ms"]

        )

        row["Writing_Duration_ms"] = self.mutate_duration(

            row["Writing_Duration_ms"]

        )

        # Audio

        row["Audio_Peak"] = self.mutate_audio(

            row["Audio_Peak"]

        )

        row["Audio_Average"] = self.mutate_audio(

            row["Audio_Average"]

        )

        if row["Audio_Average"] > row["Audio_Peak"]:

            row["Audio_Average"] = int(

                row["Audio_Peak"] * 0.80

            )

        # Motor

        row["Touch_Count"] = self.mutate_count(

            row["Touch_Count"]

        )

        row["Stroke_Count"] = self.mutate_count(

            row["Stroke_Count"]

        )

        return row