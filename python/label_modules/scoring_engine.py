import numpy as np


class ScoringEngine:

    def calculate_score(self, row):

        score = 0.0

        # ------------------------------------
        # Language (40%)
        # ------------------------------------

        score += (100 - row["Speech_Accuracy"]) * 0.12

        score += (100 - row["Handwriting_Accuracy"]) * 0.12

        score += row["Speech_WER"] * 8

        score += row["Handwriting_WER"] * 8

        # ------------------------------------
        # Reading (20%)
        # ------------------------------------

        score += row["Reading_Difficulty"] * 0.20

        score += row["Reading_Delay_Per_Word"] * 0.01

        # ------------------------------------
        # Motor (20%)
        # ------------------------------------

        score += row["Graphomotor_Difficulty"] * 0.15

        score += row["Motor_Load_Index"] * 0.15

        # ------------------------------------
        # Cognitive (20%)
        # ------------------------------------

        score += row["Accuracy_Gap"] * 0.40

        score += row["WER_Gap"] * 10

        return float(score)