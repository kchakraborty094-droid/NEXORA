# 🎓 NEXORA
### AI-Powered Student Performance Prediction System

NEXORA is a machine learning-based student performance prediction system designed to analyse academic and personal factors and estimate students' final mathematics grades.

Built using Python, Machine Learning and Streamlit, NEXORA provides an interactive web application with student prediction, early prediction and academic analytics features.

---

## 🚀 Project Overview

NEXORA aims to demonstrate how machine learning can be used in educational data analysis to estimate student academic performance.

The system uses the UCI Student Performance Dataset and implements Random Forest Regression to generate predictions based on student information.

It provides two prediction approaches:

- **Student Prediction:** Uses previous academic grades (G1 and G2) along with other student information.
- **Early Prediction:** Estimates final performance without requiring G1 and G2.

---

## ✨ Key Features

### 🏠 Home
- Introduction to the NEXORA system.
- Overview of its capabilities.
- Navigation to different application sections.

### 🎯 Student Prediction
- Predicts estimated final mathematics grades.
- Uses previous grades and student-related information.
- Displays prediction results interactively.

### 🔮 Early Prediction
- Predicts student performance without G1 and G2.
- Uses personal, family, social and academic information.
- Demonstrates early-stage academic prediction.

### 📊 Analytics Dashboard
- Interactive student performance analysis.
- Student age distribution.
- Study-time distribution.
- Final grade distribution.
- Study-time versus average final grade.
- Correlation heatmap.
- Interactive dataset exploration.

### ℹ️ About NEXORA
- Project introduction.
- Technology overview.
- Dataset information.
- Prediction limitations.

---

## 🧠 Machine Learning Methodology

The project follows these major steps:

1. Dataset collection.
2. Data loading and exploration.
3. Exploratory Data Analysis (EDA).
4. Data preprocessing.
5. Categorical feature encoding.
6. Training and testing data splitting.
7. Machine learning model development.
8. Model evaluation.
9. Model saving using Joblib.
10. Integration with the Streamlit application.

### Algorithms Implemented

- Linear Regression
- Random Forest Regression

Random Forest Regression is used as the primary prediction algorithm.

---

## 📈 Model Performance

The models were evaluated using the following metrics:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R-squared (R²)

### Main Prediction Model

| Evaluation Metric | Result |
|---|---:|
| MAE | 1.16 |
| MSE | 3.80 |
| RMSE | 1.95 |
| R² Score | 0.81 |

### Early Prediction Model

| Evaluation Metric | Result |
|---|---:|
| MAE | 3.15 |
| MSE | 15.49 |
| RMSE | 3.94 |
| R² Score | 0.24 |

The main prediction model performs better because it includes previous academic grades, which have a strong relationship with the final grade.

The early prediction model does not use G1 and G2, making its predictions more challenging.

*These results are based on the project's original train-test evaluation.*

---

## 🗂️ Dataset Information

**Dataset:** Student Performance Dataset

**Source:** UCI Machine Learning Repository

**Subject:** Mathematics

**Records:** 395 students

**Features:** 33 original columns

The dataset contains information about students' demographic backgrounds, family relationships, study habits, school-related activities and academic performance.

Dataset source:

https://archive.ics.uci.edu/dataset/320/student

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Scikit-learn | Machine learning |
| Joblib | Model serialization |
| Streamlit | Web application development |
| HTML & CSS | Interface customization |
| Google Colab | Model development and experimentation |
| Visual Studio Code | Application development |
| Git & GitHub | Version control and project hosting |

---

## 📁 Project Structure

```text
NEXORA/
│
├── data/
│   └── student-mat.csv
│
├── models/
│   ├── nexora_random_forest.pkl
│   └── nexora_early_prediction.pkl
│
├── notebooks/
│   └── NEXORA_Student_Performance_Analysis.ipynb
│
├── app.py
├── prediction_engine.py
├── analytics_dashboard.py
├── test_models.py
├── test_prediction.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation and Execution

Follow these steps to run NEXORA locally.

### 1. Clone the Repository

```bash
git clone https://github.com/kchakraborty094-droid/NEXORA.git
```

### 2. Navigate to the Project Directory

```bash
cd NEXORA
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
python -m streamlit run app.py
```

### 5. Open the Application

The application will normally open at:

```text
http://localhost:8501
```

---

## ⚠️ Important Disclaimer

NEXORA is an educational machine learning project.

The predictions generated by the system are estimates based on patterns identified in the training dataset. They are not guaranteed examination results.

The model's performance depends on the dataset, selected features and training methodology.

The system should not be used as the sole basis for academic decisions.

---

## 🎯 Project Objective

The primary objective of NEXORA is to demonstrate the practical application of Data Science and Machine Learning in educational performance analysis through an interactive web-based prediction system.

---

### Developed as an Academic Data Science & Machine Learning Project

**NEXORA — Making Student Performance Analysis Smarter.**