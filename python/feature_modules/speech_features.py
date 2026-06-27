from feature_modules.dataset_utils import (
    safe_divide,
    ms_to_seconds,
)


def add_speech_features(df):

    # ---------------------------------------
    # Speech Error Rate
    # ---------------------------------------

    df["Speech_Error_Rate"] = (
        100 - df["Speech_Accuracy"]
    )

    # ---------------------------------------
    # Speech Time Per Word
    # ---------------------------------------

    df["Speech_Time_Per_Word"] = df.apply(

        lambda row: safe_divide(

            ms_to_seconds(
                row["Voice_Duration_ms"]
            ),

            row["Word_Count"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Speech Speed
    # Words Per Second
    # ---------------------------------------

    df["Speech_Speed"] = df.apply(

        lambda row: safe_divide(

            row["Word_Count"],

            ms_to_seconds(
                row["Voice_Duration_ms"]
            ),

        ),

        axis=1,

    )

    # ---------------------------------------
    # Speech Efficiency
    # ---------------------------------------

    df["Speech_Efficiency"] = df.apply(

        lambda row: safe_divide(

            row["Speech_Accuracy"],

            ms_to_seconds(
                row["Voice_Duration_ms"]
            ),

        ),

        axis=1,

    )

    # ---------------------------------------
    # Speech Confidence
    # ---------------------------------------

    df["Speech_Confidence"] = df.apply(

        lambda row: safe_divide(

            row["Speech_Accuracy"],

            row["Speech_WER"] + 1,

        ),

        axis=1,

    )

    # ---------------------------------------
    # Pronunciation Difficulty
    # ---------------------------------------

    df["Pronunciation_Difficulty"] = (

        df["Speech_Error_Rate"]

        * df["Speech_Time_Per_Word"]

    )

    # ---------------------------------------
    # Speech Fluency Index
    # ---------------------------------------

    df["Speech_Fluency_Index"] = df.apply(

        lambda row: safe_divide(

            row["Speech_Speed"],

            row["Speech_WER"] + 1,

        ),

        axis=1,

    )

    return df