def add_timing_features(df):
    
    # ---------------------------------------
    # Total Assessment Time
    # ---------------------------------------

    df["Total_Time"] = (

        df["Reading_Delay_ms"]

        + df["Voice_Duration_ms"]

        + df["Writing_Duration_ms"]

    )

    # ---------------------------------------
    # Reading Ratio
    # ---------------------------------------

    df["Reading_Ratio"] = (

        df["Reading_Delay_ms"]

        / df["Total_Time"]

    )

    # ---------------------------------------
    # Speaking Ratio
    # ---------------------------------------

    df["Speaking_Ratio"] = (

        df["Voice_Duration_ms"]

        / df["Total_Time"]

    )

    # ---------------------------------------
    # Writing Ratio
    # ---------------------------------------

    df["Writing_Ratio"] = (

        df["Writing_Duration_ms"]

        / df["Total_Time"]

    )

    return df