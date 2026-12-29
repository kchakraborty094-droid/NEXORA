# NEXORA - Prediction Engine Test

from prediction_engine import (
    predict_final_grade,
    predict_early_grade
)

# Sample student information
student = {
    "school": "GP",
    "sex": "F",
    "age": 17,
    "address": "U",
    "famsize": "GT3",
    "Pstatus": "T",
    "Medu": 4,
    "Fedu": 4,
    "Mjob": "teacher",
    "Fjob": "other",
    "reason": "course",
    "guardian": "mother",
    "traveltime": 2,
    "studytime": 2,
    "failures": 0,
    "schoolsup": "no",
    "famsup": "yes",
    "paid": "no",
    "activities": "yes",
    "nursery": "yes",
    "higher": "yes",
    "internet": "yes",
    "romantic": "no",
    "famrel": 4,
    "freetime": 3,
    "goout": 3,
    "Dalc": 1,
    "Walc": 1,
    "health": 3,
    "absences": 2,
    "G1": 12,
    "G2": 13
}

# Main prediction
main_result = predict_final_grade(student)

# Early prediction
early_result = predict_early_grade(student)

print("NEXORA - Prediction Engine Test")
print("--------------------------------")

print("Main Model Prediction:", main_result, "/ 20")
print("Early Model Prediction:", early_result, "/ 20")

print("--------------------------------")
print("Both Prediction Functions Executed!")