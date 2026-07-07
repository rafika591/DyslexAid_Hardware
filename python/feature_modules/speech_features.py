from feature_modules.dataset_utils import (
    safe_divide,
    ms_to_seconds,
)


def add_speech_features(df):

    # ---------------------------------------
    # Speech Error Rate (%)
    # ---------------------------------------

    df["Speech_Error_Rate"] = (

        100 - df["Speech_Accuracy"]

    )

    # ---------------------------------------
    # Speech Time Per Word (sec/word)
    # ---------------------------------------

    df["Speech_Time_Per_Word"] = df.apply(

        lambda row: safe_divide(

            ms_to_seconds(

                row["Voice_Duration_ms"]

            ),

            row["Word_Count"]

        ),

        axis=1

    )

    # ---------------------------------------
    # Speech Speed (words/sec)
    # ---------------------------------------

    df["Speech_Speed"] = df.apply(

        lambda row: safe_divide(

            row["Word_Count"],

            ms_to_seconds(

                row["Voice_Duration_ms"]

            )

        ),

        axis=1

    )

    # ---------------------------------------
    # Speech Efficiency
    #
    # Fast + Accurate = High
    # Slow + Accurate = Medium
    # Fast + Wrong = Medium
    # Slow + Wrong = Low
    # ---------------------------------------

    df["Speech_Efficiency"] = (

        df["Speech_Speed"]

        *

        (df["Speech_Accuracy"] / 100)

    )

    # ---------------------------------------
    # Speech Confidence
    #
    # Accuracy weighted by WER
    # ---------------------------------------

    df["Speech_Confidence"] = (

        df["Speech_Accuracy"]

        *

        (1 - df["Speech_WER"])

    )

    # ---------------------------------------
    # Pronunciation Difficulty
    # ---------------------------------------

    df["Pronunciation_Difficulty"] = (

        df["Speech_Error_Rate"]

        *

        df["Speech_Time_Per_Word"]

    )

    # ---------------------------------------
    # Speech Fluency Index
    #
    # Fast speech with low WER
    # ---------------------------------------

    df["Speech_Fluency_Index"] = (

        df["Speech_Speed"]

        *

        (1 - df["Speech_WER"])

    )

    return df