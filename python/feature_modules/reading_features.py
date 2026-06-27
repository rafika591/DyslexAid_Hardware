from feature_modules.dataset_utils import (
    safe_divide,
)


def add_reading_features(df):

    # ---------------------------------------
    # Reading Speed
    # Words per Second
    # ---------------------------------------

    df["Reading_Speed"] = df.apply(

        lambda row: safe_divide(

            row["Word_Count"],

            row["Reading_Delay_ms"] / 1000,

        ),

        axis=1,

    )

    # ---------------------------------------
    # Reading Delay Per Word
    # ---------------------------------------

    df["Reading_Delay_Per_Word"] = df.apply(

        lambda row: safe_divide(

            row["Reading_Delay_ms"],

            row["Word_Count"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Reading Efficiency
    # ---------------------------------------

    df["Reading_Efficiency"] = df.apply(

        lambda row: safe_divide(

            row["Speech_Accuracy"],

            row["Reading_Delay_ms"] / 1000,

        ),

        axis=1,

    )

    return df