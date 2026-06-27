from feature_modules.dataset_utils import (
    safe_divide,
    ms_to_seconds,
)


def add_handwriting_features(df):

    # ---------------------------------------
    # Handwriting Error Rate
    # ---------------------------------------

    df["Handwriting_Error_Rate"] = (
        100 - df["Handwriting_Accuracy"]
    )

    # ---------------------------------------
    # Writing Time Per Word
    # ---------------------------------------

    df["Writing_Time_Per_Word"] = df.apply(

        lambda row: safe_divide(

            ms_to_seconds(
                row["Writing_Duration_ms"]
            ),

            row["Word_Count"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Writing Speed
    # Words Per Second
    # ---------------------------------------

    df["Writing_Speed"] = df.apply(

        lambda row: safe_divide(

            row["Word_Count"],

            ms_to_seconds(
                row["Writing_Duration_ms"]
            ),

        ),

        axis=1,

    )

    # ---------------------------------------
    # Writing Efficiency
    # ---------------------------------------

    df["Writing_Efficiency"] = df.apply(

        lambda row: safe_divide(

            row["Handwriting_Accuracy"],

            ms_to_seconds(
                row["Writing_Duration_ms"]
            ),

        ),

        axis=1,

    )

    # ---------------------------------------
    # Writing Confidence
    # ---------------------------------------

    df["Writing_Confidence"] = df.apply(

        lambda row: safe_divide(

            row["Handwriting_Accuracy"],

            row["Handwriting_WER"] + 1,

        ),

        axis=1,

    )

    # ---------------------------------------
    # Writing Difficulty
    # ---------------------------------------

    df["Writing_Difficulty"] = (

        df["Handwriting_Error_Rate"]

        * df["Writing_Time_Per_Word"]

    )

    # ---------------------------------------
    # Writing Fluency Index
    # ---------------------------------------

    df["Writing_Fluency_Index"] = df.apply(

        lambda row: safe_divide(

            row["Writing_Speed"],

            row["Handwriting_WER"] + 1,

        ),

        axis=1,

    )

    # ---------------------------------------
    # Motor Precision
    # ---------------------------------------

    df["Motor_Precision"] = df.apply(

        lambda row: safe_divide(

            row["Stroke_Count"],

            row["Touch_Count"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Touches Per Word
    # ---------------------------------------

    df["Touches_Per_Word"] = df.apply(

        lambda row: safe_divide(

            row["Touch_Count"],

            row["Word_Count"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Strokes Per Word
    # ---------------------------------------

    df["Strokes_Per_Word"] = df.apply(

        lambda row: safe_divide(

            row["Stroke_Count"],

            row["Word_Count"],

        ),

        axis=1,

    )

    return df