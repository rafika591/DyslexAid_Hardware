from feature_modules.dataset_utils import (
    safe_divide,
    ms_to_seconds,
)


def add_motor_features(df):

    # ---------------------------------------
    # Touches Per Stroke
    # ---------------------------------------

    df["Touches_Per_Stroke"] = df.apply(

        lambda row: safe_divide(

            row["Touch_Count"],

            row["Stroke_Count"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Touches Per Second
    # ---------------------------------------

    df["Touches_Per_Second"] = df.apply(

        lambda row: safe_divide(

            row["Touch_Count"],

            ms_to_seconds(
                row["Writing_Duration_ms"]
            ),

        ),

        axis=1,

    )

    # ---------------------------------------
    # Strokes Per Second
    # ---------------------------------------

    df["Strokes_Per_Second"] = df.apply(

        lambda row: safe_divide(

            row["Stroke_Count"],

            ms_to_seconds(
                row["Writing_Duration_ms"]
            ),

        ),

        axis=1,

    )

    # ---------------------------------------
    # Motor Stability Index
    # ---------------------------------------

    df["Motor_Stability_Index"] = df.apply(

        lambda row: safe_divide(

            row["Stroke_Count"],

            row["Touch_Count"] + 1,

        ),

        axis=1,

    )

    # ---------------------------------------
    # Motor Control Score
    # ---------------------------------------

    df["Motor_Control_Score"] = (

        df["Motor_Stability_Index"]

        * df["Handwriting_Accuracy"]

    )

    # ---------------------------------------
    # Stroke Density
    # ---------------------------------------

    df["Stroke_Density"] = df.apply(

        lambda row: safe_divide(

            row["Stroke_Count"],

            row["Word_Count"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Touch Density
    # ---------------------------------------

    df["Touch_Density"] = df.apply(

        lambda row: safe_divide(

            row["Touch_Count"],

            row["Word_Count"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Motor Efficiency
    # ---------------------------------------

    df["Motor_Efficiency"] = df.apply(

        lambda row: safe_divide(

            df.loc[row.name, "Handwriting_Accuracy"],

            row["Touch_Count"],

        ),

        axis=1,

    )

    # ---------------------------------------
    # Motor Load Index
    # ---------------------------------------

    df["Motor_Load_Index"] = (

        df["Touches_Per_Stroke"]

        * df["Writing_Time_Per_Word"]

    )

    # ---------------------------------------
    # Graphomotor Difficulty Index
    # ---------------------------------------

    df["Graphomotor_Difficulty"] = (

        df["Motor_Load_Index"]

        * df["Handwriting_Error_Rate"]

    )

    return df