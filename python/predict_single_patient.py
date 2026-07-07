import joblib
import pandas as pd

# ==========================================
# Load Model
# ==========================================

print()

print("=====================================")
print("DyslexAid AI Prediction Engine")
print("=====================================")

model = joblib.load(

    "models/best_model.pkl"

)

scaler = joblib.load(

    "models/scaler.pkl"

)

print("Model Loaded")

print("Scaler Loaded")

# ==========================================
# Load Patient File
# ==========================================

patient_file = "patient.csv"

patient = pd.read_csv(

    patient_file

)

print()

print("Patient Loaded")

print(patient.shape)

# ==========================================
# Remove Non ML Columns
# ==========================================

drop_columns = [

    "Session_ID",

    "User_ID",

    "Target_Text",

    "Speech_Text",

    "Handwriting_Text",

    "Timestamp",

    "Severity",

    "Label",

    "Risk_Score",

    "Overall_Cognitive_Score",

    "Learning_Efficiency_Score",

    "Dyslexia_Severity_Index",

    "Composite_Performance_Score",

    "Executive_Function_Index",

    "Language_Difficulty_Index",

    "Motor_Difficulty_Index",

    "Reading_Difficulty_Index",

    "Writing_Difficulty_Index"

]

existing = [

    c

    for c in drop_columns

    if c in patient.columns

]

X = patient.drop(

    columns=existing

)

print()

print("Feature Shape")

print(X.shape)

# ==========================================
# Scale
# ==========================================

X = scaler.transform(

    X

)

print()

print("Scaling Completed")
# ==========================================
# Prediction
# ==========================================

prediction = model.predict(X)

probability = model.predict_proba(X)

# ==========================================
# Label Mapping
# ==========================================

label_map = {

    0: "Normal",

    1: "Mild",

    2: "Moderate",

    3: "Severe"

}

predicted_label = int(prediction[0])

predicted_severity = label_map[predicted_label]

confidence = probability[0].max() * 100

# ==========================================
# Probability Report
# ==========================================

print()

print("=====================================")
print("DYSLEXAID AI REPORT")
print("=====================================")

print()

print("Prediction")

print("-----------------------------")

print("Label       :", predicted_label)

print("Severity    :", predicted_severity)

print("Confidence  :", round(confidence,2), "%")

print()

print("Probability Distribution")

print("-----------------------------")

for i in range(4):

    print(

        f"{label_map[i]:<10} : {probability[0][i]*100:.2f}%"

    )

print()

# ==========================================
# Save Prediction
# ==========================================

result = pd.DataFrame({

    "Predicted_Label":[predicted_label],

    "Predicted_Severity":[predicted_severity],

    "Confidence":[round(confidence,2)]

})

result.to_csv(

    "patient_prediction.csv",

    index=False

)

print("Prediction Saved")

print("patient_prediction.csv")

print()

print("=====================================")
print("PREDICTION COMPLETED")
print("=====================================")