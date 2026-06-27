from feature_modules.dataset_utils import (
    safe_divide,
)


def add_composite_features(df):

    # ---------------------------------------
    # Cognitive Load Index
    # ---------------------------------------

    df["Cognitive_Load_Index"] = (

        df["Reading_Delay_Per_Word"]

        +

        df["Speech_Time_Per_Word"]

        +

        df["Writing_Time_Per_Word"]

    ) / 3

    # ---------------------------------------
    # Language Difficulty Index
    # ---------------------------------------

    df["Language_Difficulty_Index"] = (

        df["Speech_Error_Rate"]

        +

        df["Handwriting_Error_Rate"]

    ) / 2

    # ---------------------------------------
    # Motor Difficulty Index
    # ---------------------------------------

    df["Motor_Difficulty_Index"] = (

        df["Graphomotor_Difficulty"]

        +

        df["Motor_Load_Index"]

    ) / 2

    # ---------------------------------------
    # Reading Difficulty Index
    # ---------------------------------------

    df["Reading_Difficulty_Index"] = (

        100

        -

        df["Reading_Efficiency"]

    )

    # ---------------------------------------
    # Writing Difficulty Index
    # ---------------------------------------

    df["Writing_Difficulty_Index"] = (

        df["Writing_Difficulty"]

    )

    # ---------------------------------------
    # Executive Function Index
    # ---------------------------------------

    df["Executive_Function_Index"] = (

        df["Processing_Consistency"]

        +

        df["Motor_Control_Score"]

    ) / 2

    # ---------------------------------------
    # Overall Cognitive Score
    # ---------------------------------------

    df["Overall_Cognitive_Score"] = (

        df["Multimodal_Accuracy"]

        +

        df["Processing_Consistency"]

        +

        df["Executive_Function_Index"]

    ) / 3

    # ---------------------------------------
    # Dyslexia Severity Index
    # ---------------------------------------

    df["Dyslexia_Severity_Index"] = (

        df["Language_Difficulty_Index"]

        +

        df["Motor_Difficulty_Index"]

        +

        df["Reading_Difficulty_Index"]

    ) / 3

    # ---------------------------------------
    # Learning Efficiency Score
    # ---------------------------------------

    df["Learning_Efficiency_Score"] = (

        df["Overall_Cognitive_Score"]

        -

        df["Dyslexia_Severity_Index"]

    )

    # ---------------------------------------
    # Composite Performance Score
    # ---------------------------------------

    df["Composite_Performance_Score"] = (

        df["Speech_Efficiency"]

        +

        df["Writing_Efficiency"]

        +

        df["Motor_Efficiency"]

    ) / 3

    return df