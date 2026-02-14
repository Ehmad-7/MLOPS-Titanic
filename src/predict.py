import pandas as pd
import joblib
import os

model = joblib.load("models/model.pkl")

X_test = pd.read_csv("models/X_test.csv")

predictions = model.predict(X_test)

os.makedirs("results", exist_ok=True)

pd.DataFrame(predictions, columns=["Prediction"]).to_csv("results/predictions.csv", index=False)

print("Predictions generated.")
