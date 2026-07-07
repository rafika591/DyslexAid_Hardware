import pandas as pd


class LabelEncoder:

    def __init__(self):

        self.label_mapping = {

            "Normal": 0,

            "Mild": 1,

            "Moderate": 2,

            "Severe": 3,

        }

    # ---------------------------------------
    # Encode Labels
    # ---------------------------------------

    def encode(self, y):

        encoded_y = y.map(
            self.label_mapping
        )

        print()

        print("========================================")
        print("LABEL ENCODING")
        print("========================================")

        print()

        print("Mapping Used:")

        for key, value in self.label_mapping.items():

            print(f"{key} -> {value}")

        print()

        print("Encoded Labels:")

        print(encoded_y.head())

        print()

        return encoded_y


if __name__ == "__main__":

    from dataset_loader import DatasetLoader
    from feature_selector import FeatureSelector

    loader = DatasetLoader()

    df = loader.load()

    selector = FeatureSelector()

    X, y = selector.select(df)

    encoder = LabelEncoder()

    y = encoder.encode(y)