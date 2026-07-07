import pandas as pd


class DatasetLoader:

    def __init__(self):

        self.dataset_path = (
            "features/labeled_dataset.csv"
        )

    # ---------------------------------------
    # Load Dataset
    # ---------------------------------------

    def load(self):

        df = pd.read_csv(
            self.dataset_path
        )

        print()

        print("========================================")
        print("DYSLEXAID DATASET LOADED")
        print("========================================")

        print()

        print("Dataset Path :")
        print(self.dataset_path)

        print()

        print("Rows    :", len(df))
        print("Columns :", len(df.columns))

        print()

        return df


if __name__ == "__main__":

    loader = DatasetLoader()

    dataset = loader.load()

    print(dataset.head())

    print()

    print("Dataset Loaded Successfully.")