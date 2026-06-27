import pandas as pd


class DatasetReport:

    def process(self):

        df = pd.read_csv(
            "features/labeled_dataset.csv"
        )

        print()
        print("==========================================")
        print("      DYSLEXAID DATASET REPORT")
        print("==========================================")
        print()

        # ---------------------------------------
        # Basic Information
        # ---------------------------------------

        print("Total Samples :", len(df))
        print("Total Features:", len(df.columns))

        print()

        # ---------------------------------------
        # Missing Values
        # ---------------------------------------

        print("Missing Values")

        print(
            df.isnull().sum()
        )

        print()

        # ---------------------------------------
        # Duplicate Rows
        # ---------------------------------------

        duplicates = df.duplicated().sum()

        print("Duplicate Rows :", duplicates)

        print()

        # ---------------------------------------
        # Class Distribution
        # ---------------------------------------

        print("Class Distribution")

        print(
            df["Dyslexia_Level"].value_counts()
        )

        print()

        # ---------------------------------------
        # Class Percentage
        # ---------------------------------------

        print("Class Percentage")

        print(

            (

                df["Dyslexia_Level"]

                .value_counts(normalize=True)

                * 100

            ).round(2)

        )

        print()

        # ---------------------------------------
        # Numerical Statistics
        # ---------------------------------------

        print("Dataset Statistics")

        print(

            df.describe()

        )

        print()

        # ---------------------------------------
        # Feature Names
        # ---------------------------------------

        print("Feature Names")

        for column in df.columns:

            print(column)

        print()

        print("==========================================")
        print("REPORT GENERATED SUCCESSFULLY")
        print("==========================================")
        print()


if __name__ == "__main__":

    report = DatasetReport()

    report.process()