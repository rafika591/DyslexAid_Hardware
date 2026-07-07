from feature_modules.dataset_utils import (
    safe_divide,
)


def add_reading_features(df):

    # ---------------------------------------
    # Reading Speed (words/sec)
    # ---------------------------------------

    df["Reading_Speed"] = df.apply(

        lambda row: safe_divide(

            row["Word_Count"],

            row["Reading_Delay_ms"] / 1000

        ),

        axis=1

    )

    # ---------------------------------------
    # Reading Delay Per Word (ms/word)
    # ---------------------------------------

    df["Reading_Delay_Per_Word"] = df.apply(

        lambda row: safe_divide(

            row["Reading_Delay_ms"],

            row["Word_Count"]

        ),

        axis=1

    )

    # ---------------------------------------
    # Reading Efficiency
    #
    # Fast Reading + Accurate Speech
    # ---------------------------------------

    df["Reading_Efficiency"] = (

        df["Reading_Speed"]

        *

        (df["Speech_Accuracy"] / 100)

    )

    # ---------------------------------------
    # Reading Fluency
    #
    # Fast Reading + Low WER
    # ---------------------------------------

    df["Reading_Fluency"] = (

        df["Reading_Speed"]

        *

        (1 - df["Speech_WER"])

    )

    # ---------------------------------------
    # Reading Difficulty
    #
    # Long delay + Errors
    # ---------------------------------------

    df["Reading_Difficulty"] = (

        df["Reading_Delay_Per_Word"]

        *

        (df["Speech_Error_Rate"] / 100)

    )

    # ---------------------------------------
    # Reading Confidence
    #
    # Accuracy weighted by WER
    # ---------------------------------------

    df["Reading_Confidence"] = (

        df["Speech_Accuracy"]

        *

        (1 - df["Speech_WER"])

    )

    return df