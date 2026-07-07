import os
import pandas as pd

from label_modules.scoring_engine import ScoringEngine
from label_modules.label_rules import LabelRules


class LabelGenerator:

    def __init__(self):

        self.input_file = "features/master_assessment_features.csv"

        self.output_folder = "labels"

        self.output_file = os.path.join(

            self.output_folder,

            "labeled_dataset.csv"

        )

        os.makedirs(

            self.output_folder,

            exist_ok=True

        )

    # ----------------------------------------

    def load_dataset(self):

        print()

        print("Loading Feature Dataset...")

        self.df = pd.read_csv(

            self.input_file

        )

        print()

        print("Rows :", len(self.df))

        print("Columns :", len(self.df.columns))

    # ----------------------------------------

    def calculate_scores(self):

        scorer = ScoringEngine()

        self.df["Risk_Score"] = self.df.apply(

            scorer.calculate_score,

            axis=1

        )

    # ----------------------------------------

    def generate_labels(self):

        rules = LabelRules()

        self.df = rules.assign_labels(

            self.df

        )

    # ----------------------------------------

    def save_dataset(self):

        self.df.to_csv(

            self.output_file,

            index=False

        )

        print()

        print("==============================")

        print("LABEL GENERATION COMPLETED")

        print("==============================")

        print()

        print(self.output_file)

        print()

        print("Label Distribution")

        print()

        print(

            self.df["Severity"].value_counts()

        )

        print()

        print(

            self.df["Label"].value_counts()

        )

    # ----------------------------------------

    def run(self):

        self.load_dataset()

        self.calculate_scores()

        self.generate_labels()

        self.save_dataset()


if __name__ == "__main__":

    LabelGenerator().run()