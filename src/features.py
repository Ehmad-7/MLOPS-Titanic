import pandas as pd
import os

df = pd.read_csv("data/processed/cleaned.csv")

df["FamilySize"] = df["SibSp"] + df["Parch"] + 1

df = df.drop(columns=["Name", "Ticket", "PassengerId"])

os.makedirs("features", exist_ok=True)
df.to_csv("features/features.csv", index=False)

print("Feature engineering completed.")