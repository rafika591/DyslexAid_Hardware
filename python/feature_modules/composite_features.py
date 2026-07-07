from feature_modules.dataset_utils import (
    safe_divide,
)


def add_composite_features(df):

    # ---------------------------------------
    # Cognitive Load
    # ---------------------------------------

    df["Cognitive_Load_Index"] = (

        df["Reading_Delay_Per_Word"]

        +

        df["Speech_Time_Per_Word"]

        +

        df["Writing_Time_Per_Word"]

    ) / 3

    # ---------------------------------------
    # Language Difficulty
    # ---------------------------------------

    df["Language_Difficulty_Index"] = (

        df["Speech_Error_Rate"]

        +

        df["Handwriting_Error_Rate"]

    ) / 2

    # ---------------------------------------
    # Motor Difficulty
    # ---------------------------------------

    df["Motor_Difficulty_Index"] = (

        df["Graphomotor_Difficulty"]

        +

        df["Motor_Load_Index"]

    ) / 2

    # ---------------------------------------
    # Reading Difficulty
    # ---------------------------------------

    df["Reading_Difficulty_Index"] = (

        df["Reading_Difficulty"]

    )

    # ---------------------------------------
    # Writing Difficulty
    # ---------------------------------------

    df["Writing_Difficulty_Index"] = (

        df["Writing_Difficulty"]

    )

    # ---------------------------------------
    # Executive Function
    # ---------------------------------------

    df["Executive_Function_Index"] = (

        (

            df["Processing_Consistency"]

            *100

        )

        +

        (

            df["Motor_Control_Score"]

            *100

        )

    ) /2

    # ---------------------------------------
    # Overall Cognitive
    # ---------------------------------------

    df["Overall_Cognitive_Score"] = (

        df["Overall_Accuracy"]

        +

        df["Executive_Function_Index"]

    ) /2

    # ---------------------------------------
    # Dyslexia Severity
    # ---------------------------------------

    df["Dyslexia_Severity_Index"] = (

        df["Language_Difficulty_Index"]

        +

        df["Motor_Difficulty_Index"]

        +

        df["Reading_Difficulty_Index"]

    ) /3

    # ---------------------------------------
    # Learning Efficiency
    # ---------------------------------------

    df["Learning_Efficiency_Score"] = (

        100

        -

        df["Dyslexia_Severity_Index"]

    )

    # ---------------------------------------
    # Composite Performance
    # ---------------------------------------

    df["Composite_Performance_Score"] = (

        df["Overall_Accuracy"]

        +

        df["Learning_Efficiency_Score"]

    ) /2

    return df