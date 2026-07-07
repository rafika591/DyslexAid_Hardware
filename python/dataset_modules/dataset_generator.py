import os
import pandas as pd
import numpy as np
from dataset_modules.distribution_analyzer import DistributionAnalyzer
from dataset_modules.synthetic_engine import SyntheticEngine
from dataset_modules.mutation_engine import MutationEngine
from dataset_modules.correlation_engine import CorrelationEngine

class DatasetGenerator:

    def __init__(self):

        self.input_file = "features/assessment_features.csv"

        self.output_folder = "synthetic"

        self.output_file = os.path.join(
            self.output_folder,
            "synthetic_dataset.csv"
        )

        os.makedirs(
            self.output_folder,
            exist_ok=True
        )

        self.df = None

        self.numeric_columns = []

        self.statistics = {}
        
        self.analyzer = None
        
        self.synthetic_engine = None
        
        self.mutation_engine = None

        self.correlation_engine = None

    # ----------------------------------------
    # Load Dataset
    # ----------------------------------------

    def load_dataset(self):

        print("\nLoading Feature Dataset...\n")

        self.df = pd.read_csv(
            self.input_file
        )

        print("Rows :", len(self.df))
        print("Columns :", len(self.df.columns))

        return self.df

    # ----------------------------------------
    # Detect Numeric Columns
    # ----------------------------------------

    def detect_numeric_columns(self):

        self.numeric_columns = self.df.select_dtypes(
            include=np.number
        ).columns.tolist()

        print("\nNumeric Features :", len(self.numeric_columns))

        return self.numeric_columns

    # ----------------------------------------
    # Analyze Dataset Distribution
    # ----------------------------------------

    def analyze_distribution(self):

        print("\nAnalyzing Dataset...\n")

        self.statistics = {}

        self.analyzer = DistributionAnalyzer(self.df)

        self.statistics = self.analyzer.analyze(self.numeric_columns)
        
        self.analyzer.summary()

        print("Analysis Completed.")

        return self.statistics

    # ----------------------------------------
    # Display Summary
    # ----------------------------------------

    def summary(self):

        print("\n========== DATASET SUMMARY ==========\n")

        print("Total Rows :", len(self.df))

        print("Total Features :", len(self.df.columns))

        print("Numeric Features :", len(self.numeric_columns))

        print()
    # ---------------------------------------------------
# Generate Synthetic Dataset V2
# ---------------------------------------------------

    def generate_dataset(
        self,
        number_of_rows=100
    ):

        print()

        print("Generating Synthetic Dataset V2...")

        self.mutation_engine = MutationEngine(
            self.df
        )

        self.correlation_engine = CorrelationEngine()

        synthetic_rows = []

        for _ in range(number_of_rows):
            # ------------------------------
            # Choose Real User
            # ------------------------------
            row = self.mutation_engine.choose_seed()

            # ------------------------------
            # Controlled Mutation
            # ------------------------------
            row = self.mutation_engine.mutate(
                row,
                self.numeric_columns,
                mutation_strength=0.08
            )

            # ------------------------------
            # Behaviour Rules
            # ------------------------------
            row = self.correlation_engine.apply(
                row
            )

            synthetic_rows.append(row)

        synthetic_df = pd.DataFrame(
            synthetic_rows
        )

        synthetic_df.to_csv(
            self.output_file,
            index=False
        )

        print()
        print("====================================")
        print("Synthetic Dataset Created")
        print("====================================")
        print()
        print(self.output_file)
        print()
        print("Rows :", len(synthetic_df))
        print("Columns :", len(synthetic_df.columns))

    # ----------------------------------------
    # Run
    # ----------------------------------------

    def run(self):
        self.load_dataset()
        self.detect_numeric_columns()
        self.analyze_distribution()
        self.summary()
        self.generate_dataset(
            number_of_rows=100
        )


if __name__ == "__main__":

    generator = DatasetGenerator()

    generator.run()