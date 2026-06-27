import pandas as pd


class DatasetAnalyzer:

    def process(self):

        df = pd.read_csv(
            "features/labeled_dataset.csv"
        )

        print()
        print("===================================")
        print("DATASET ANALYSIS")
        print("===================================")
        print()

        print("Total Samples :", len(df))
        print()

        print("Class Distribution")
        print()

        counts = df["Dyslexia_Level"].value_counts()

        print(counts)

        print()

        print("Class Percentage")
        print()

        percentage = (

            df["Dyslexia_Level"]
            .value_counts(normalize=True)
            * 100

        ).round(2)

        print(percentage)

        print()

        print("===================================")
        print("ANALYSIS COMPLETED")
        print("===================================")
        print()


if __name__ == "__main__":

    analyzer = DatasetAnalyzer()

    analyzer.process()