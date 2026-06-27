from feature_modules.dataset_utils import (
    safe_divide,
)


def add_cognitive_features(df):

    # ---------------------------------------
    # Overall Accuracy
    # ---------------------------------------

    df["Overall_Accuracy"] = (

        df["Speech_Accuracy"]

        + df["Handwriting_Accuracy"]

    ) / 2

    # ---------------------------------------
    # Overall WER
    # ---------------------------------------

    df["Overall_WER"] = (

        df["Speech_WER"]

        + df["Handwriting_WER"]

    ) / 2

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
    # Speech / Handwriting Ratio
    # ---------------------------------------

    df["Speech_to_Handwriting"] = df.apply(

        lambda row: safe_divide(

            row["Speech_Accuracy"],

            row["Handwriting_Accuracy"],

        ),

        axis=1,

    )

    return df