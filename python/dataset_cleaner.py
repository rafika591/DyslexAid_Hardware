import os
import pandas as pd


class DatasetCleaner:

    def __init__(self):

        self.input_file = (

            "merged/master_assessment.csv"

        )

        self.output_folder = "cleaned"

        self.output_file = os.path.join(

            self.output_folder,

            "clean_master_assessment.csv"

        )

        os.makedirs(

            self.output_folder,

            exist_ok=True

        )

    # ----------------------------------
    # Load Dataset
    # ----------------------------------

    def load(self):

        print()

        print("Loading Master Dataset...")

        self.df = pd.read_csv(

            self.input_file

        )

        print()

        print("Rows :", len(self.df))

        print("Columns :", len(self.df.columns))

    # ----------------------------------
    # Clean Dataset
    # ----------------------------------

    def clean(self):

        df = self.df.copy()

        # ------------------------------
        # Accuracy
        # ------------------------------

        df["Speech_Accuracy"] = (

            df["Speech_Accuracy"]

            .clip(0, 100)

        )

        df["Handwriting_Accuracy"] = (

            df["Handwriting_Accuracy"]

            .clip(0, 100)

        )

        # ------------------------------
        # WER
        # ------------------------------

        df["Speech_WER"] = (

            df["Speech_WER"]

            .clip(0, 3)

        )

        df["Handwriting_WER"] = (

            df["Handwriting_WER"]

            .clip(0, 3)

        )

        # ------------------------------
        # Voice Duration
        # ------------------------------

        df["Voice_Duration_ms"] = (

            df["Voice_Duration_ms"]

            .clip(

                lower=500,

                upper=60000

            )

        )

        # ------------------------------
        # Reading Delay
        # ------------------------------

        df["Reading_Delay_ms"] = (

            df["Reading_Delay_ms"]

            .clip(

                lower=0,

                upper=15000

            )

        )

        # ------------------------------
        # Writing Duration
        # ------------------------------

        df["Writing_Duration_ms"] = (

            df["Writing_Duration_ms"]

            .clip(

                lower=1000,

                upper=120000

            )

        )

        # ------------------------------
        # Audio Values
        # ------------------------------

        df["Audio_Peak"] = (

            df["Audio_Peak"]

            .clip(lower=0)

        )

        df["Audio_Average"] = (

            df["Audio_Average"]

            .clip(lower=0)

        )

        # ------------------------------
        # Touch Count
        # ------------------------------

        df["Touch_Count"] = (

            df["Touch_Count"]

            .clip(lower=1)

        )

        # ------------------------------
        # Stroke Count
        # ------------------------------

        df["Stroke_Count"] = (

            df["Stroke_Count"]

            .clip(lower=1)

        )

        self.cleaned_df = df

    # ----------------------------------
    # Save
    # ----------------------------------

    def save(self):

        self.cleaned_df.to_csv(

            self.output_file,

            index=False

        )

        print()

        print("===========================")

        print("DATASET CLEANED")

        print("===========================")

        print()

        print(self.output_file)

        print()

        print(

            "Rows :",

            len(self.cleaned_df)

        )

        print(

            "Columns :",

            len(self.cleaned_df.columns)

        )

    # ----------------------------------

    def run(self):

        self.load()

        self.clean()

        self.save()


if __name__ == "__main__":

    DatasetCleaner().run()