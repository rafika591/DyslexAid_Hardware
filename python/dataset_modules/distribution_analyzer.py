import numpy as np


class DistributionAnalyzer:

    def __init__(self, dataframe):

        self.df = dataframe

        self.statistics = {}

    # ------------------------------------
    # Analyze Numeric Features
    # ------------------------------------

    def analyze(self, numeric_columns):

        self.statistics = {}

        for column in numeric_columns:

            values = self.df[column].dropna()

            self.statistics[column] = {

                "min": float(values.min()),

                "max": float(values.max()),

                "mean": float(values.mean()),

                "median": float(values.median()),

                "std": float(values.std()),

                "q1": float(values.quantile(0.25)),

                "q3": float(values.quantile(0.75))

            }

        return self.statistics

    # ------------------------------------
    # Get Statistics
    # ------------------------------------

    def get(self, feature):

        return self.statistics.get(feature, None)

    # ------------------------------------
    # Print Summary
    # ------------------------------------

    def summary(self):

        print()

        print("========== DISTRIBUTION SUMMARY ==========")

        print()

        print("Total Numeric Features :", len(self.statistics))

        print()

        for feature in list(self.statistics.keys())[:10]:

            s = self.statistics[feature]

            print(feature)

            print(" Mean   :", round(s["mean"], 3))

            print(" Std    :", round(s["std"], 3))

            print(" Median :", round(s["median"], 3))

            print(" Min    :", s["min"])

            print(" Max    :", s["max"])

            print()