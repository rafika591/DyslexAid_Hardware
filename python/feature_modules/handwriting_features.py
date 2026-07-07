from feature_modules.dataset_utils import (
    safe_divide,
    ms_to_seconds,
)


def add_handwriting_features(df):

    # ---------------------------------------
    # Handwriting Error Rate (%)
    # ---------------------------------------

    df["Handwriting_Error_Rate"] = (

        100 - df["Handwriting_Accuracy"]

    )

    # ---------------------------------------
    # Writing Time Per Word (sec/word)
    # ---------------------------------------

    df["Writing_Time_Per_Word"] = df.apply(

        lambda row: safe_divide(

            ms_to_seconds(

                row["Writing_Duration_ms"]

            ),

            row["Word_Count"]

        ),

        axis=1

    )

    # ---------------------------------------
    # Writing Speed (words/sec)
    # ---------------------------------------

    df["Writing_Speed"] = df.apply(

        lambda row: safe_divide(

            row["Word_Count"],

            ms_to_seconds(

                row["Writing_Duration_ms"]

            )

        ),

        axis=1

    )

    # ---------------------------------------
    # Writing Efficiency
    #
    # Fast + Accurate Writing
    # ---------------------------------------

    df["Writing_Efficiency"] = (

        df["Writing_Speed"]

        *

        (df["Handwriting_Accuracy"] / 100)

    )

    # ---------------------------------------
    # Writing Confidence
    #
    # Accuracy weighted by WER
    # ---------------------------------------

    df["Writing_Confidence"] = (

        df["Handwriting_Accuracy"]

        *

        (1 - df["Handwriting_WER"])

    )

    # ---------------------------------------
    # Writing Difficulty
    # ---------------------------------------

    df["Writing_Difficulty"] = (

        df["Handwriting_Error_Rate"]

        *

        df["Writing_Time_Per_Word"]

    )

    # ---------------------------------------
    # Writing Fluency Index
    #
    # Fast Writing + Low WER
    # ---------------------------------------

    df["Writing_Fluency_Index"] = (

        df["Writing_Speed"]

        *

        (1 - df["Handwriting_WER"])

    )

    # ---------------------------------------
    # Motor Precision
    #
    # Lower touches per stroke
    # generally indicates better control.
    # Precision is strokes/touches.
    # ---------------------------------------

    df["Motor_Precision"] = df.apply(

        lambda row: safe_divide(

            row["Stroke_Count"],

            row["Touch_Count"]

        ),

        axis=1

    )

    # ---------------------------------------
    # Touches Per Word
    # ---------------------------------------

    df["Touches_Per_Word"] = df.apply(

        lambda row: safe_divide(

            row["Touch_Count"],

            row["Word_Count"]

        ),

        axis=1

    )

    # ---------------------------------------
    # Strokes Per Word
    # ---------------------------------------

    df["Strokes_Per_Word"] = df.apply(

        lambda row: safe_divide(

            row["Stroke_Count"],

            row["Word_Count"]

        ),

        axis=1

    )

    # ---------------------------------------
    # Stroke Density
    #
    # Stroke complexity
    # ---------------------------------------

    df["Stroke_Density"] = df.apply(

        lambda row: safe_divide(

            row["Stroke_Count"],

            row["Writing_Duration_ms"] / 1000

        ),

        axis=1

    )

    # ---------------------------------------
    # Touch Density
    #
    # Motor activity per second
    # ---------------------------------------

    df["Touch_Density"] = df.apply(

        lambda row: safe_divide(

            row["Touch_Count"],

            row["Writing_Duration_ms"] / 1000

        ),

        axis=1

    )

    return df