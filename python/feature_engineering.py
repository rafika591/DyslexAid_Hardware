import os
import pandas as pd

from feature_modules.dataset_utils import count_words
from feature_modules.speech_features import add_speech_features
from feature_modules.handwriting_features import add_handwriting_features
from feature_modules.motor_features import add_motor_features
from feature_modules.timing_features import add_timing_features
from feature_modules.cognitive_features import add_cognitive_features
from feature_modules.reading_features import add_reading_features
from feature_modules.cross_modal_features import add_cross_modal_features
from feature_modules.composite_features import add_composite_features
from feature_modules.feature_validation import validate_features


class FeatureEngineer:

    def __init__(self):

        os.makedirs(
            "features",
            exist_ok=True
        )

    # ---------------------------------------
    # Count Words
    # ---------------------------------------

    def count_words(self, sentence):

        if pd.isna(sentence):
            return 0

        return len(str(sentence).split())

    # ---------------------------------------
    # Feature Engineering
    # ---------------------------------------

    def process(self):

        # ---------------------------------------
        # Dataset Priority
        #
        # 1. Clean Dataset
        # 2. Master Dataset
        # 3. Original Dataset
        # ---------------------------------------

        clean_dataset = "cleaned/clean_master_assessment.csv"

        master_dataset = "merged/master_assessment.csv"

        real_dataset = "dataset/assessment.csv"

        # ---------------------------------------

        if os.path.exists(clean_dataset):

            dataset = clean_dataset

            print()
            print("Using CLEAN DATASET")

        elif os.path.exists(master_dataset):

            dataset = master_dataset

            print()
            print("Using MASTER DATASET")

        else:

            dataset = real_dataset

            print()
            print("Using ORIGINAL DATASET")

        print()
        print("Loading :", dataset)
        print()

        df = pd.read_csv(dataset)

        # ---------------------------------------
        # Word Count
        # ---------------------------------------

        df["Word_Count"] = df["Target_Text"].apply(
            self.count_words
        )

        # ---------------------------------------
        # Feature Modules
        # ---------------------------------------

        df = add_speech_features(df)

        df = add_handwriting_features(df)

        df = add_motor_features(df)

        df = add_timing_features(df)

        df = add_cognitive_features(df)

        df = add_reading_features(df)

        df = add_cross_modal_features(df)

        df = add_composite_features(df)

        # ---------------------------------------
        # Validation
        # ---------------------------------------

        validate_features(df)

        # ---------------------------------------
        # Save
        # ---------------------------------------

        output_file = "features/master_assessment_features.csv"

        df.to_csv(

            output_file,

            index=False

        )

        # ---------------------------------------

        print()

        print("=======================================")
        print("FEATURE ENGINEERING COMPLETED")
        print("=======================================")

        print()

        print("Output File :")

        print(output_file)

        print()

        print("Rows :", len(df))

        print("Columns :", len(df.columns))

        print()

        print(df.shape)

        print()

        print(df.describe())

        print()

        print("=======================================")

        print("FIRST 5 ROWS")

        print("=======================================")

        print()

        print(df.head())

        print()

        print("Feature Names")

        print()

        for col in df.columns:

            print(col)

        print()

        print("Total Features :", len(df.columns))

        print()


if __name__ == "__main__":

    FeatureEngineer().process()