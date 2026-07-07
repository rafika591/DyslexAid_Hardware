import pandas as pd

print("\n========================================")
print("GENERATING SAMPLE CSV")
print("========================================")

df = pd.read_csv("labels/labeled_dataset.csv")

drop_columns = [
    "User_ID",
    "Target_Text",
    "Speech_Text",
    "Handwriting_Text",
    "Timestamp",
    "Severity",
    "Label"
]

existing = [c for c in drop_columns if c in df.columns]
df.drop(columns=existing, inplace=True)

sample = pd.DataFrame(columns=df.columns)

sample.loc[0] = [0] * len(df.columns)

sample.to_csv("sample_prediction.csv", index=False)

print("\nSample File Generated Successfully")

print("\nSaved As : sample_prediction.csv")

print("\nTotal Features :", len(df.columns))

print("\n========================================")
