import os
import pandas as pd


class MergeEngine:

    def __init__(self):

        self.real_file = "dataset/assessment.csv"

        self.synthetic_file = "synthetic/synthetic_assessment.csv"

        self.output_folder = "merged"

        self.output_file = os.path.join(

            self.output_folder,

            "merged_assessment.csv"

        )

        os.makedirs(

            self.output_folder,

            exist_ok=True

        )

    # ---------------------------------------
    # Merge Datasets
    # ---------------------------------------

    def merge(self):

        print()

        print("Loading Real Dataset...")

        real_df = pd.read_csv(

            self.real_file

        )

        print("Rows :", len(real_df))

        print()

        print("Loading Synthetic Dataset...")

        synthetic_df = pd.read_csv(

            self.synthetic_file

        )

        print("Rows :", len(synthetic_df))

        print()

        merged_df = pd.concat(

            [

                real_df,

                synthetic_df

            ],

            ignore_index=True

        )

        merged_df.to_csv(

            self.output_file,

            index=False

        )

        print()

        print("===============================")

        print("MERGE COMPLETED")

        print("===============================")

        print()

        print("Output :")

        print(self.output_file)

        print()

        print("Total Rows :", len(merged_df))

        print("Columns :", len(merged_df.columns))

        print()