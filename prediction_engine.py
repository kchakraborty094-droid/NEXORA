import pandas as pd
import joblib

# -----------------------------------------
# NEXORA - Load Trained Machine Learning Models
# -----------------------------------------

main_model_data = joblib.load(
    "models/nexora_random_forest.pkl"
)

early_model_data = joblib.load(
    "models/nexora_early_prediction.pkl"
)

main_model = main_model_data["model"]
early_model = early_model_data["model"]

main_features = main_model_data["features"]
early_features = early_model_data["features"]


# -----------------------------------------
# Categorical Feature Definitions
# -----------------------------------------

categorical_columns = {
    "school": ["GP", "MS"],
    "sex": ["F", "M"],
    "address": ["R", "U"],
    "famsize": ["GT3", "LE3"],
    "Pstatus": ["A", "T"],
    "Mjob": ["at_home", "health", "other", "services", "teacher"],
    "Fjob": ["at_home", "health", "other", "services", "teacher"],
    "reason": ["course", "home", "other", "reputation"],
    "guardian": ["father", "mother", "other"],
    "schoolsup": ["no", "yes"],
    "famsup": ["no", "yes"],
    "paid": ["no", "yes"],
    "activities": ["no", "yes"],
    "nursery": ["no", "yes"],
    "higher": ["no", "yes"],
    "internet": ["no", "yes"],
    "romantic": ["no", "yes"]
}


# -----------------------------------------
# Prepare Student Data
# -----------------------------------------

def prepare_student_data(student_data, features):

    data = pd.DataFrame([student_data])

    # Apply the same categorical encoding used during training
    for column, categories in categorical_columns.items():
        data[column] = pd.Categorical(
            data[column],
            categories=categories
        )

    encoded_data = pd.get_dummies(
        data,
        drop_first=True,
        dtype=int
    )

    # Match the exact feature names and order
    encoded_data = encoded_data.reindex(
        columns=features,
        fill_value=0
    )

    return encoded_data


# -----------------------------------------
# Main Prediction Function
# -----------------------------------------

def predict_final_grade(student_data):

    processed_data = prepare_student_data(
        student_data,
        main_features
    )

    prediction = main_model.predict(processed_data)

    return round(float(prediction[0]), 2)


# -----------------------------------------
# Early Prediction Function
# -----------------------------------------

def predict_early_grade(student_data):

    processed_data = prepare_student_data(
        student_data,
        early_features
    )

    prediction = early_model.predict(processed_data)

    return round(float(prediction[0]), 2)