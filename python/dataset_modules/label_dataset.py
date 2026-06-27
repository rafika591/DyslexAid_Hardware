import os
import pandas as pd


class DatasetLabeler:

    def __init__(self):

        os.makedirs(
            "features",
            exist_ok=True
        )

    # ---------------------------------------
    # Assign Label
    # ---------------------------------------

    def assign_label(
        self,
        row,
    ):

        score = 0

        # -------------------------
        # Speech
        # -------------------------

        if row["Speech_Accuracy"] < 80:
            score += 1

        if row["Speech_WER"] > 0.25:
            score += 1

        # -------------------------
        # Handwriting
        # -------------------------

        if row["Handwriting_Accuracy"] < 80:
            score += 1

        if row["Handwriting_WER"] > 0.25:
            score += 1

        # -------------------------
        # Reading
        # -------------------------

        if row["Reading_Delay_ms"] > 1500:
            score += 1

        # -------------------------
        # Writing
        # -------------------------

        if row["Writing_Duration_ms"] > 20000:
            score += 1

        # -------------------------
        # Final Label
        # -------------------------

        if score <= 1:
            return "Normal"

        elif score <= 3:
            return "Mild"

        elif score <= 5:
            return "Moderate"

        else:
            return "Severe"

    # ---------------------------------------
    # Process Dataset
    # ---------------------------------------

    def process(self):

        df = pd.read_csv(
            "features/assessment_features.csv"
        )

        df["Dyslexia_Level"] = df.apply(

            self.assign_label,

            axis=1,

        )

        output = (
            "features/labeled_dataset.csv"
        )

        df.to_csv(

            output,

            index=False,

        )

        print()

        print("===================================")
        print("LABELING COMPLETED")
        print("===================================")

        print()

        print("Saved :", output)

        print()

        print(df["Dyslexia_Level"].value_counts())

        print()


if __name__ == "__main__":

    labeler = DatasetLabeler()

    labeler.process()