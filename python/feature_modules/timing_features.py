from feature_modules.dataset_utils import (
    safe_divide,
)


def add_timing_features(df):

    # ---------------------------------------
    # Total Assessment Time (ms)
    # ---------------------------------------

    df["Total_Time"] = (

        df["Reading_Delay_ms"]

        + df["Voice_Duration_ms"]

        + df["Writing_Duration_ms"]

    )

    # ---------------------------------------
    # Reading Time Ratio
    # ---------------------------------------

    df["Reading_Ratio"] = df.apply(

        lambda row: safe_divide(

            row["Reading_Delay_ms"],

            row["Total_Time"]

        ),

        axis=1

    )

    # ---------------------------------------
    # Speaking Time Ratio
    # ---------------------------------------

    df["Speaking_Ratio"] = df.apply(

        lambda row: safe_divide(

            row["Voice_Duration_ms"],

            row["Total_Time"]

        ),

        axis=1

    )

    # ---------------------------------------
    # Writing Time Ratio
    # ---------------------------------------

    df["Writing_Ratio"] = df.apply(

        lambda row: safe_divide(

            row["Writing_Duration_ms"],

            row["Total_Time"]

        ),

        axis=1

    )

    # ---------------------------------------
    # Active Time
    # (Speaking + Writing)
    # ---------------------------------------

    df["Active_Time"] = (

        df["Voice_Duration_ms"]

        + df["Writing_Duration_ms"]

    )

    # ---------------------------------------
    # Active Time Ratio
    # ---------------------------------------

    df["Active_Time_Ratio"] = df.apply(

        lambda row: safe_divide(

            row["Active_Time"],

            row["Total_Time"]

        ),

        axis=1

    )

    return df