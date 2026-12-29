import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path


# ============================================================
# NEXORA - ANALYTICS DASHBOARD
# ============================================================

@st.cache_data
def load_dataset():

    file_path = Path(__file__).parent / "data" / "student-mat.csv"

    df = pd.read_csv(file_path, sep=";")

    return df


# ============================================================
# CUSTOM INFORMATION CARD
# ============================================================

def information_card(message):

    st.html(f"""
    <div style="
        background:#172554;
        border:1px solid #294477;
        border-left:3px solid #38BDF8;
        border-radius:9px;
        padding:14px 18px;
        margin:12px 0;
        color:#DCEBFA;
        font-size:14px;
        line-height:1.7;
    ">
        {message}
    </div>
    """)


# ============================================================
# MAIN DASHBOARD FUNCTION
# ============================================================

def show_analytics_dashboard():

    df = load_dataset()

    st.title("📊 NEXORA Analytics Dashboard")

    st.write(
        "Explore student performance through real-world "
        "data analysis and visualisations."
    )

    st.divider()

    # --------------------------------------------------------
    # 1. DATASET OVERVIEW
    # --------------------------------------------------------

    st.subheader("📌 Dataset Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Total Students", len(df))

    with col2:
        st.metric(
            "Average Final Grade",
            f"{df['G3'].mean():.2f} / 20"
        )

    with col3:
        st.metric(
            "Average Age",
            f"{df['age'].mean():.1f} years"
        )

    with col4:
        st.metric(
            "Average Absences",
            f"{df['absences'].mean():.1f}"
        )

    st.divider()

    # --------------------------------------------------------
    # 2. STUDENT AGE DISTRIBUTION
    # --------------------------------------------------------

    st.subheader("📈 Student Age Distribution")

    fig1, ax1 = plt.subplots(figsize=(9, 4))

    sns.histplot(
        data=df,
        x="age",
        bins=10,
        kde=True,
        ax=ax1
    )

    ax1.set_xlabel("Age")
    ax1.set_ylabel("Number of Students")
    ax1.set_title("Distribution of Student Ages")

    st.pyplot(fig1)
    plt.close(fig1)

    st.divider()

    # --------------------------------------------------------
    # 3. STUDY TIME DISTRIBUTION
    # --------------------------------------------------------

    st.subheader("📚 Student Study Time Distribution")

    study_labels = {
        1: "Less than 2 hours",
        2: "2–5 hours",
        3: "5–10 hours",
        4: "More than 10 hours"
    }

    study_counts = df["studytime"].value_counts().sort_index()

    fig2, ax2 = plt.subplots(figsize=(9, 4))

    sns.barplot(
        x=[study_labels[i] for i in study_counts.index],
        y=study_counts.values,
        ax=ax2
    )

    ax2.set_xlabel("Weekly Study Time")
    ax2.set_ylabel("Number of Students")
    ax2.set_title("Distribution of Students by Study Time")

    for container in ax2.containers:
        ax2.bar_label(container)

    plt.xticks(rotation=10)

    st.pyplot(fig2)
    plt.close(fig2)

    st.divider()

    # --------------------------------------------------------
    # 4. FINAL GRADE DISTRIBUTION
    # --------------------------------------------------------

    st.subheader("🎯 Final Grade Distribution")

    fig3, ax3 = plt.subplots(figsize=(9, 4))

    sns.histplot(
        data=df,
        x="G3",
        bins=20,
        kde=True,
        ax=ax3
    )

    ax3.set_xlabel("Final Grade (G3)")
    ax3.set_ylabel("Number of Students")
    ax3.set_title("Distribution of Final Grades")

    st.pyplot(fig3)
    plt.close(fig3)

    st.divider()

    # --------------------------------------------------------
    # 5. STUDY TIME VS AVERAGE FINAL GRADE
    # --------------------------------------------------------

    st.subheader("📊 Study Time vs Average Final Grade")

    average_grades = (
        df.groupby("studytime")["G3"]
        .mean()
        .reset_index()
    )

    average_grades["Study Time"] = (
        average_grades["studytime"].map(study_labels)
    )

    fig4, ax4 = plt.subplots(figsize=(9, 4))

    sns.barplot(
        data=average_grades,
        x="Study Time",
        y="G3",
        ax=ax4
    )

    ax4.set_xlabel("Weekly Study Time")
    ax4.set_ylabel("Average Final Grade")
    ax4.set_title("Study Time vs Average Final Grade")
    ax4.set_ylim(0, 20)

    for container in ax4.containers:
        ax4.bar_label(container, fmt="%.2f")

    plt.xticks(rotation=10)

    st.pyplot(fig4)
    plt.close(fig4)

    st.divider()

    # --------------------------------------------------------
    # 6. CORRELATION HEATMAP
    # --------------------------------------------------------

    st.subheader("🔥 Student Performance Correlation")

    numeric_df = df.select_dtypes(include="number")

    correlation = numeric_df.corr()

    fig5, ax5 = plt.subplots(figsize=(12, 8))

    sns.heatmap(
        correlation,
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        linewidths=0.5,
        ax=ax5
    )

    ax5.set_title("Correlation Heatmap")

    plt.tight_layout()

    st.pyplot(fig5)
    plt.close(fig5)

    st.divider()

    # --------------------------------------------------------
    # 7. INTERACTIVE DATASET PREVIEW
    # --------------------------------------------------------

    st.subheader("📋 Student Dataset Preview")

    st.write(
        "Explore the original student performance dataset."
    )

    number_of_records = st.slider(
        "Number of student records to display:",
        min_value=5,
        max_value=len(df),
        value=20,
        step=5
    )

    selected_columns = st.multiselect(
        "Select columns to display:",
        options=df.columns.tolist(),
        default=df.columns.tolist()[:8]
    )

    if selected_columns:

        st.dataframe(
            df[selected_columns].head(number_of_records),
            width="stretch",
            height=400,
            hide_index=True
        )

        st.caption(
            f"Showing {min(number_of_records, len(df))} "
            f"records out of {len(df)} total students."
        )

    else:

        information_card(
            "Please select at least one column to display."
        )

    st.divider()

    # --------------------------------------------------------
    # 8. DATASET INFORMATION
    # --------------------------------------------------------

    st.subheader("ℹ️ About the Dataset")

    st.write("""
    **Dataset:** UCI Student Performance Dataset

    **Subject:** Mathematics

    **Total Records:** 395 students

    **Total Features:** 33 columns

    **Target Variable:** G3 (Final Grade)

    **Data Source:** University of California, Irvine (UCI)
    """)

    information_card(
        "<strong>Note:</strong> Correlation indicates statistical "
        "relationships between variables. It does not establish causation."
    )

    st.caption(
        "NEXORA | AI-powered Student Performance Prediction System"
    )