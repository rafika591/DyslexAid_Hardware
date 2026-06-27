from feature_modules.dataset_utils import (
    safe_divide,
)


def add_cross_modal_features(df):

    # ---------------------------------------
    # Accuracy Gap
    # ---------------------------------------

    df["Accuracy_Gap"] = (

        abs(

            df["Speech_Accuracy"]

            -

            df["Handwriting_Accuracy"]

        )

    )

    # ---------------------------------------
    # WER Gap
    # ---------------------------------------

    df["WER_Gap"] = (

        abs(

            df["Speech_WER"]

            -

            df["Handwriting_WER"]

        )

    )

    # ---------------------------------------
    # Speech / Handwriting Accuracy Ratio
    # ---------------------------------------

    df["Speech_Handwriting_Ratio"] = df.apply(

        lambda row: safe_divide(

            row["Speech_Accuracy"],

            row["Handwriting_Accuracy"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Speech / Writing Speed Ratio
    # ---------------------------------------

    df["Speech_Writing_Speed_Ratio"] = df.apply(

        lambda row: safe_divide(

            row["Speech_Speed"],

            row["Writing_Speed"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Speech / Writing Time Ratio
    # ---------------------------------------

    df["Speech_Writing_Time_Ratio"] = df.apply(

        lambda row: safe_divide(

            row["Voice_Duration_ms"],

            row["Writing_Duration_ms"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Multimodal Accuracy
    # ---------------------------------------

    df["Multimodal_Accuracy"] = (

        df["Speech_Accuracy"]

        +

        df["Handwriting_Accuracy"]

    ) / 2

    # ---------------------------------------
    # Multimodal Error
    # ---------------------------------------

    df["Multimodal_Error"] = (

        df["Speech_Error_Rate"]

        +

        df["Handwriting_Error_Rate"]

    ) / 2

    # ---------------------------------------
    # Multimodal Fluency
    # ---------------------------------------

    df["Multimodal_Fluency"] = (

        df["Speech_Fluency_Index"]

        +

        df["Writing_Fluency_Index"]

    ) / 2

    # ---------------------------------------
    # Processing Consistency
    # ---------------------------------------

    df["Processing_Consistency"] = (

        100

        -

        df["Accuracy_Gap"]

    )

    # ---------------------------------------
    # Multimodal Efficiency
    # ---------------------------------------

    df["Multimodal_Efficiency"] = (

        df["Speech_Efficiency"]

        +

        df["Writing_Efficiency"]

    ) / 2

    return df