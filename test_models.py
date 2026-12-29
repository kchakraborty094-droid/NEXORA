# NEXORA - Machine Learning Model Loading Test

import joblib

# Load the trained models
main_model = joblib.load(
    "models/nexora_random_forest.pkl"
)

early_model = joblib.load(
    "models/nexora_early_prediction.pkl"
)

print("NEXORA - Model Loading Test")
print("----------------------------")

print("Main Model Loaded Successfully!")
print("Main Model Features:", len(main_model["features"]))

print()

print("Early Prediction Model Loaded Successfully!")
print("Early Model Features:", len(early_model["features"]))

print()
print("Both Models Are Ready!")