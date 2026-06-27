import pandas as pd


class FeatureSelector:

    def __init__(self):

        self.label_column = "Dyslexia_Level"

    # ---------------------------------------
    # Select Features
    # ---------------------------------------

    def select(self, df):

        ignored_columns = [

            "Session_ID",
            "User_ID",
            "Sentence_ID",
            "Target_Text",
            "Speech_Text",
            "Handwriting_Text",
            "Timestamp",

        ]

        feature_columns = [

            column

            for column in df.columns

            if column not in ignored_columns
            and column != self.label_column

        ]

        X = df[feature_columns]

        y = df[self.label_column]

        print()

        print("========================================")
        print("FEATURE SELECTION")
        print("========================================")

        print()

        print("Selected Features :", len(feature_columns))

        print()

        for feature in feature_columns:

            print(feature)

        print()

        print("Feature Matrix Shape :", X.shape)

        print("Label Shape          :", y.shape)

        print()

        return X, y


if __name__ == "__main__":

    from dataset_loader import DatasetLoader

    loader = DatasetLoader()

    df = loader.load()

    selector = FeatureSelector()

    X, y = selector.select(df)