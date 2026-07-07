from feature_modules.dataset_utils import (
    safe_divide,
)


def add_cognitive_features(df):

    # ---------------------------------------
    # Overall Accuracy
    # ---------------------------------------

    df["Overall_Accuracy"] = (

        df["Speech_Accuracy"]

        +

        df["Handwriting_Accuracy"]

    ) / 2

    # ---------------------------------------
    # Overall WER
    # ---------------------------------------

    df["Overall_WER"] = (

        df["Speech_WER"]

        +

        df["Handwriting_WER"]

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
    # Modality Consistency
    #
    # Higher is better
    # ---------------------------------------

    df["Modality_Consistency"] = (

        100

        -

        df["Accuracy_Gap"]

    )

    # ---------------------------------------
    # Error Consistency
    #
    # Lower WER gap = better
    # ---------------------------------------

    df["Error_Consistency"] = (

        1

        -

        df["WER_Gap"]

    )

    # ---------------------------------------
    # Speech Advantage
    #
    # Positive:
    # Speech better
    #
    # Negative:
    # Handwriting better
    # ---------------------------------------

    df["Speech_Advantage"] = (

        df["Speech_Accuracy"]

        -

        df["Handwriting_Accuracy"]

    )

    return df