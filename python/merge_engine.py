import os
import pandas as pd


class MergeEngine:

    def __init__(self):

        self.real_file = "dataset/assessment.csv"

        self.synthetic_file = "synthetic/synthetic_assessment.csv"

        self.output_folder = "merged"

        self.output_file = os.path.join(

            self.output_folder,

            "master_assessment.csv"

        )

        os.makedirs(

            self.output_folder,

            exist_ok=True

        )

    # ------------------------------------
    # Load datasets
    # ------------------------------------

    def load(self):

        print()

        print("Loading datasets...")

        self.real_df = pd.read_csv(

            self.real_file

        )

        self.synthetic_df = pd.read_csv(

            self.synthetic_file

        )

        print()

        print("Real Rows :", len(self.real_df))

        print("Synthetic Rows :", len(self.synthetic_df))

    # ------------------------------------
    # Merge
    # ------------------------------------

    def merge(self):

        master = pd.concat(

            [

                self.real_df,

                self.synthetic_df

            ],

            ignore_index=True

        )

        master.to_csv(

            self.output_file,

            index=False

        )

        print()

        print("==============================")

        print("MASTER DATASET CREATED")

        print("==============================")

        print()

        print(self.output_file)

        print()

        print("Rows :", len(master))

        print("Columns :", len(master.columns))

    # ------------------------------------

    def run(self):

        self.load()

        self.merge()


if __name__ == "__main__":

    MergeEngine().run()