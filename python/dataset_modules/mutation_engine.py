import random
import numpy as np


class MutationEngine:

    def __init__(self, dataframe):

        self.df = dataframe

    # ------------------------------------------
    # Select Random Real Row
    # ------------------------------------------

    def choose_seed(self):

        index = random.randint(

            0,

            len(self.df) - 1

        )

        return self.df.iloc[index].copy()

    # ------------------------------------------
    # Controlled Mutation
    # ------------------------------------------

    def mutate(

        self,

        row,

        numeric_columns,

        mutation_strength=0.05

    ):

        for feature in numeric_columns:

            value = row[feature]

            if isinstance(value, (int, float, np.integer, np.floating)):

                noise = np.random.normal(

                    0,

                    abs(value) * mutation_strength + 0.5

                )

                row[feature] = value + noise

        return row