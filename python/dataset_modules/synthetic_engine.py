import numpy as np


class SyntheticEngine:

    def __init__(self, statistics):

        self.statistics = statistics

    # ------------------------------------------------
    # Generate Single Numeric Value
    # ------------------------------------------------

    def generate_value(self, feature):

        stats = self.statistics[feature]

        mean = stats["mean"]

        std = stats["std"]

        minimum = stats["min"]

        maximum = stats["max"]

        # ----------------------------
        # Gaussian Sampling
        # ----------------------------

        value = np.random.normal(

            loc=mean,

            scale=std

        )

        # ----------------------------
        # Clip Inside Real Range
        # ----------------------------

        value = np.clip(

            value,

            minimum,

            maximum

        )

        return value

    # ------------------------------------------------
    # Generate Complete Numeric Row
    # ------------------------------------------------

    def generate_numeric_row(

        self,

        numeric_columns,

    ):

        row = {}

        for feature in numeric_columns:

            row[feature] = self.generate_value(

                feature

            )

        return row