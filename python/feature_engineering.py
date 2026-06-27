import os
import pandas as pd
import numpy as np
from feature_modules.dataset_utils import count_words
from feature_modules.speech_features import add_speech_features
from feature_modules.handwriting_features import (
    add_handwriting_features,
)
from feature_modules.motor_features import (
    add_motor_features,
)
from feature_modules.timing_features import (
    add_timing_features,
)

from feature_modules.cognitive_features import (
    add_cognitive_features,
)
from feature_modules.reading_features import (
    add_reading_features,
)
from feature_modules.cross_modal_features import (
    add_cross_modal_features,
)
from feature_modules.composite_features import (
    add_composite_features,
)
from feature_modules.feature_validation import (
    validate_features,
)

class FeatureEngineer:

    def __init__(self):

        os.makedirs(
            "features",
            exist_ok=True
        )

    def safe_divide(self, numerator, denominator):

        if denominator == 0:
            return 0.0

        return numerator / denominator

    def count_words(self, sentence):

        if pd.isna(sentence):
            return 0

        return len(
            str(sentence).split()
        )

    def ms_to_seconds(self, milliseconds):

        return milliseconds / 1000.0

    def normalize_percentage(self, value):

        return value / 100.0

    def process(self):

        df = pd.read_csv(
            "dataset/assessment.csv"
        )

        # ---------------------------------------
        # Word Count
        # ---------------------------------------

        df["Word_Count"] = df["Target_Text"].apply(
            self.count_words)
        
        df = add_speech_features(df)
        
        df = add_handwriting_features(df)
        
        df = add_motor_features(df)
        
        df = add_timing_features(df)
        
        df = add_cognitive_features(df)
        
        df = add_reading_features(df)

        df = add_cross_modal_features(df)

        df = add_composite_features(df)
        
        validate_features(df)
        # ---------------------------------------
        # Save Feature Dataset
        # ---------------------------------------

        output_file = (
            "features/assessment_features.csv"
        )

        df.to_csv(

            output_file,

            index=False,

        )

        print()

        print("===================================")
        print("FEATURE DATASET CREATED")
        print("===================================")

        print()

        print(output_file)

        print()

        print("Total Features :", len(df.columns))

        print()

        print(df.columns)

        print(df.shape)

        print(df.describe())

        print()

        print("===================================")
        print("DATASET LOADED")
        print("===================================")

        print(df.head())

        print()

        print("Rows :", len(df))
        print("Columns :", len(df.columns))

        print()


if __name__ == "__main__":

    engine = FeatureEngineer()

    engine.process()