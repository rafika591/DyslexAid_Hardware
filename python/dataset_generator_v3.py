import os
import pandas as pd

from dataset_modules.raw_mutation_engine import RawMutationEngine
from dataset_modules.dataset_validator import DatasetValidator

class DatasetGeneratorV3:

    def __init__(self):

        self.input_file = "dataset/assessment.csv"

        self.output_folder = "synthetic"

        self.output_file = os.path.join(

            self.output_folder,

            "synthetic_assessment.csv"

        )

        os.makedirs(

            self.output_folder,

            exist_ok=True

        )

    # -----------------------------------------
    # Load Assessment Dataset
    # -----------------------------------------

    def load_dataset(self):

        print()

        print("Loading Assessment Dataset...")

        self.df = pd.read_csv(

            self.input_file

        )

        print()

        print("Rows :", len(self.df))

        print("Columns :", len(self.df.columns))

    # -----------------------------------------
    # Generate Dataset
    # -----------------------------------------

    def generate(

        self,

        number_of_rows=1000

    ):

        engine = RawMutationEngine(

            self.df

        )

        synthetic_rows = []

        for i in range(number_of_rows):

            row = engine.choose_seed()

            row = engine.mutate_row(row)

            # -----------------------
            # New Session ID
            # -----------------------

            row["Session_ID"] = i + 1000

            synthetic_rows.append(row)

        synthetic_df = pd.DataFrame(

            synthetic_rows

        )

        # -------------------------------
        # Validate Dataset
        # -------------------------------

        validator = DatasetValidator()

        synthetic_df = validator.validate_dataset(

            synthetic_df

        )

        synthetic_df.to_csv(

            self.output_file,

            index=False

        )

        print()

        print("===================================")

        print("Synthetic Assessment Created")

        print("===================================")

        print()

        print(self.output_file)

        print()

        print("Rows :", len(synthetic_df))

        print("Columns :", len(synthetic_df.columns))

    # -----------------------------------------

    def run(self):

        self.load_dataset()

        self.generate(1000)


if __name__ == "__main__":

    DatasetGeneratorV3().run()