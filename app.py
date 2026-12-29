import streamlit as st
import textwrap

from prediction_engine import predict_final_grade, predict_early_grade
from analytics_dashboard import show_analytics_dashboard


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="NEXORA | Student Performance AI",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# 2. CUSTOM CSS
# ============================================================

st.html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(135deg, #0B1120 0%, #111827 100%);
    color: #E2E8F0;
}

/* HEADINGS */

h1, h2, h3, h4 {
    color: #F8FAFC !important;
    font-weight: 700 !important;
}

p, li {
    color: #CBD5E1;
}

/* SIDEBAR */

section[data-testid="stSidebar"] {
    background: #0F172A;
    border-right: 1px solid #1E293B;
}

section[data-testid="stSidebar"] * {
    color: #E2E8F0;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    background-color: #172033;
    border-radius: 8px;
    padding: 8px 12px;
    margin-bottom: 5px;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background-color: #1E3A5F;
}

/* ============================================================
   INPUT BOXES — WHITE BACKGROUND, DARK TEXT
   ============================================================ */

/* Text input and number input */

div[data-testid="stTextInput"] input,
div[data-testid="stNumberInput"] input,
div[data-baseweb="input"] input {
    background-color: #FFFFFF !important;
    color: #111827 !important;
    -webkit-text-fill-color: #111827 !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
    caret-color: #2563EB !important;
}

/* Input placeholder */

div[data-baseweb="input"] input::placeholder {
    color: #64748B !important;
    -webkit-text-fill-color: #64748B !important;
}

/* Input focus */

div[data-baseweb="input"] input:focus {
    border: 1px solid #38BDF8 !important;
    box-shadow: 0 0 0 1px #38BDF8 !important;
}

/* Number input buttons */

div[data-testid="stNumberInput"] button {
    background-color: #E2E8F0 !important;
    color: #1E293B !important;
    border-color: #CBD5E1 !important;
}

/* SELECT BOXES */

div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 8px !important;
}

/* Selected dropdown text */

div[data-testid="stSelectbox"] div[data-baseweb="select"] span {
    color: #111827 !important;
}

/* Dropdown arrow */

div[data-testid="stSelectbox"] div[data-baseweb="select"] svg {
    fill: #334155 !important;
}

/* Dropdown popup */

div[data-baseweb="popover"] {
    background-color: #FFFFFF !important;
}

div[data-baseweb="menu"] {
    background-color: #FFFFFF !important;
}

div[role="option"] {
    background-color: #FFFFFF !important;
    color: #111827 !important;
}

div[role="option"] * {
    color: #111827 !important;
}

div[role="option"]:hover {
    background-color: #DBEAFE !important;
}

/* INPUT LABELS */

div[data-testid="stWidgetLabel"] p {
    color: #CBD5E1 !important;
    font-weight: 500;
}

/* SLIDERS */

div[data-testid="stSlider"] p {
    color: #CBD5E1 !important;
}

/* ============================================================
   BUTTONS
   ============================================================ */

.stButton > button,
.stFormSubmitButton > button {
    background: #2563EB !important;
    color: #FFFFFF !important;
    border: 1px solid #3B82F6 !important;
    border-radius: 9px !important;
    padding: 10px 20px !important;
    font-weight: 600 !important;
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    background: #1D4ED8 !important;
    border-color: #60A5FA !important;
    transform: translateY(-1px);
}

/* ============================================================
   METRICS
   ============================================================ */

div[data-testid="stMetric"] {
    background: #172033;
    border: 1px solid #334155;
    padding: 15px;
    border-radius: 12px;
}

div[data-testid="stMetricLabel"] {
    color: #94A3B8 !important;
}

div[data-testid="stMetricValue"] {
    color: #38BDF8 !important;
}

/* DATAFRAME */

div[data-testid="stDataFrame"] {
    border: 1px solid #334155;
    border-radius: 10px;
}

/* DIVIDERS */

hr {
    border-color: #334155 !important;
}

/* FOOTER */

.nexora-footer {
    text-align: center;
    color: #64748B;
    padding: 25px 0 10px 0;
    font-size: 13px;
}

</style>
""")


# ============================================================
# 3. HTML RENDERING FUNCTION
# ============================================================

def render_html(content):
    st.html(textwrap.dedent(content))


# ============================================================
# 4. CUSTOM INFORMATION BOXES
# ============================================================

def information_card(message):

    render_html(f"""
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


def success_card(message):

    render_html(f"""
    <div style="
        background:#102D27;
        border:1px solid #245B49;
        border-left:3px solid #34D399;
        border-radius:9px;
        padding:14px 18px;
        margin:12px 0;
        color:#C6F6DF;
        font-size:14px;
        line-height:1.7;
    ">
        ✓ &nbsp; {message}
    </div>
    """)


def disclaimer_card(message):

    render_html(f"""
    <div style="
        background:#1C2636;
        border:1px solid #39465A;
        border-left:3px solid #94A3B8;
        border-radius:9px;
        padding:16px 18px;
        margin:12px 0;
        color:#CBD5E1;
        font-size:14px;
        line-height:1.7;
    ">
        {message}
    </div>
    """)


# ============================================================
# 5. NAVIGATION
# ============================================================

def navigate_to(page):
    st.session_state.selected_page = page


if "selected_page" not in st.session_state:
    st.session_state.selected_page = "Home"


# ============================================================
# 6. SIDEBAR
# ============================================================

with st.sidebar:

    render_html("""
    <div style="text-align:center; padding:15px 0 20px 0;">

        <div style="font-size:38px; margin-bottom:5px;">
            🎓
        </div>

        <h1 style="
            color:#38BDF8;
            font-size:27px;
            margin:0;
            letter-spacing:2px;
        ">NEXORA</h1>

        <p style="
            color:#94A3B8;
            font-size:12px;
            margin-top:5px;
        ">Student Performance AI</p>

    </div>
    """)

    st.markdown("---")

    st.markdown("### Navigation")

    selected_page = st.radio(
        "Choose a section",
        [
            "Home",
            "Student Prediction",
            "Early Prediction",
            "Analytics Dashboard",
            "About NEXORA"
        ],
        key="selected_page",
        label_visibility="collapsed"
    )

    st.markdown("---")

    render_html("""
    <div style="
        background:#172033;
        border:1px solid #334155;
        border-radius:10px;
        padding:15px;
        margin-top:15px;
    ">
        <p style="
            color:#38BDF8;
            font-weight:700;
            margin-bottom:5px;
        ">🤖 AI-Powered System</p>

        <p style="
            color:#94A3B8;
            font-size:12px;
            margin:0;
        ">
            Built with Python, Machine Learning and Streamlit.
        </p>
    </div>
    """)


# ============================================================
# 7. HOME PAGE
# ============================================================

if selected_page == "Home":

    render_html("""
    <div style="
        background:linear-gradient(120deg,#172554,#0F172A);
        border:1px solid #1D4ED8;
        border-radius:18px;
        padding:45px 35px;
        margin-bottom:30px;
        text-align:center;
    ">

        <div style="
            color:#38BDF8;
            font-size:14px;
            font-weight:700;
            letter-spacing:3px;
            margin-bottom:15px;
        ">
            WELCOME TO NEXORA
        </div>

        <h1 style="
            font-size:38px;
            color:#F8FAFC;
            margin-bottom:15px;
        ">
            Smarter Insights.<br>
            Better Student Outcomes.
        </h1>

        <p style="
            color:#CBD5E1;
            font-size:16px;
            max-width:700px;
            margin:auto;
            line-height:1.7;
        ">
            An AI-powered Student Performance Prediction System
            designed to analyse academic information and estimate
            students' final examination performance using Machine Learning.
        </p>

        <div style="
            margin-top:25px;
            color:#38BDF8;
            font-size:14px;
            font-weight:600;
        ">
            PYTHON &nbsp; | &nbsp; MACHINE LEARNING &nbsp; | &nbsp; DATA SCIENCE
        </div>

    </div>
    """)

    st.markdown("## Explore NEXORA")

    st.markdown(
        "Choose a section to explore the capabilities of the system."
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        render_html("""
        <div style="
            background:#172033;
            border:1px solid #2563EB;
            border-radius:14px;
            padding:22px;
            min-height:190px;
        ">

            <div style="font-size:30px;">🎯</div>

            <h3 style="color:#38BDF8;">
                Student Prediction
            </h3>

            <p style="
                color:#CBD5E1;
                font-size:13px;
                line-height:1.6;
            ">
                Predict final student performance using
                previous grades and other student information.
            </p>

        </div>
        """)

        if st.button(
            "Open Student Prediction",
            key="home_student",
            width="stretch"
        ):
            navigate_to("Student Prediction")
            st.rerun()

    with col2:

        render_html("""
        <div style="
            background:#172033;
            border:1px solid #0EA5E9;
            border-radius:14px;
            padding:22px;
            min-height:190px;
        ">

            <div style="font-size:30px;">🔮</div>

            <h3 style="color:#38BDF8;">
                Early Prediction
            </h3>

            <p style="
                color:#CBD5E1;
                font-size:13px;
                line-height:1.6;
            ">
                Estimate student performance without
                requiring the first and second period grades.
            </p>

        </div>
        """)

        if st.button(
            "Open Early Prediction",
            key="home_early",
            width="stretch"
        ):
            navigate_to("Early Prediction")
            st.rerun()

    with col3:

        render_html("""
        <div style="
            background:#172033;
            border:1px solid #7C3AED;
            border-radius:14px;
            padding:22px;
            min-height:190px;
        ">

            <div style="font-size:30px;">📊</div>

            <h3 style="color:#38BDF8;">
                Analytics Dashboard
            </h3>

            <p style="
                color:#CBD5E1;
                font-size:13px;
                line-height:1.6;
            ">
                Explore student data, academic patterns,
                visualisations and statistical insights.
            </p>

        </div>
        """)

        if st.button(
            "Open Analytics Dashboard",
            key="home_dashboard",
            width="stretch"
        ):
            navigate_to("Analytics Dashboard")
            st.rerun()

    st.markdown("---")

    st.markdown("## Technologies Used")

    tech1, tech2, tech3, tech4 = st.columns(4)

    technologies = [
        ("🐍", "Python", "Programming Language"),
        ("📊", "Pandas", "Data Analysis"),
        ("🤖", "Scikit-learn", "Machine Learning"),
        ("🌐", "Streamlit", "Web Application")
    ]

    for column, technology in zip(
        [tech1, tech2, tech3, tech4],
        technologies
    ):

        icon, name, description = technology

        with column:

            render_html(f"""
            <div style="
                background:#172033;
                border:1px solid #334155;
                border-radius:12px;
                padding:18px 10px;
                text-align:center;
                min-height:120px;
            ">

                <div style="font-size:27px;">{icon}</div>

                <h4 style="
                    color:#38BDF8;
                    margin:8px 0;
                ">{name}</h4>

                <p style="
                    color:#94A3B8;
                    font-size:11px;
                    margin:0;
                ">{description}</p>

            </div>
            """)

    render_html("""
    <div class="nexora-footer">
        © 2026 NEXORA | AI-powered Student Performance Prediction System
    </div>
    """)


# ============================================================
# 8. STUDENT INPUT FORM
# ============================================================

def student_input_form(include_grades=True):

    st.markdown("### Personal Information")

    col1, col2, col3 = st.columns(3)

    with col1:

        school = st.selectbox(
            "School",
            ["GP", "MS"]
        )

        sex = st.selectbox(
            "Gender",
            ["F", "M"]
        )

        age = st.number_input(
            "Age",
            min_value=15,
            max_value=22,
            value=17
        )

        address = st.selectbox(
            "Address Type",
            ["U", "R"],
            format_func=lambda x: "Urban" if x == "U" else "Rural"
        )

    with col2:

        famsize = st.selectbox(
            "Family Size",
            ["GT3", "LE3"],
            format_func=lambda x: "Greater than 3" if x == "GT3"
            else "Less than or equal to 3"
        )

        Pstatus = st.selectbox(
            "Parent Cohabitation Status",
            ["T", "A"],
            format_func=lambda x: "Living Together" if x == "T"
            else "Apart"
        )

        Medu = st.selectbox(
            "Mother's Education",
            [0, 1, 2, 3, 4]
        )

        Fedu = st.selectbox(
            "Father's Education",
            [0, 1, 2, 3, 4]
        )

    with col3:

        Mjob = st.selectbox(
            "Mother's Job",
            ["teacher", "health", "services", "at_home", "other"]
        )

        Fjob = st.selectbox(
            "Father's Job",
            ["teacher", "health", "services", "at_home", "other"]
        )

        reason = st.selectbox(
            "Reason for Choosing School",
            ["home", "reputation", "course", "other"]
        )

        guardian = st.selectbox(
            "Guardian",
            ["mother", "father", "other"]
        )

    st.markdown("---")

    st.markdown("### Academic and Social Information")

    col4, col5, col6 = st.columns(3)

    with col4:

        traveltime = st.selectbox(
            "Travel Time",
            [1, 2, 3, 4],
            format_func=lambda x: {
                1: "< 15 minutes",
                2: "15 to 30 minutes",
                3: "30 minutes to 1 hour",
                4: "> 1 hour"
            }[x]
        )

        studytime = st.selectbox(
            "Weekly Study Time",
            [1, 2, 3, 4],
            format_func=lambda x: {
                1: "< 2 hours",
                2: "2 to 5 hours",
                3: "5 to 10 hours",
                4: "> 10 hours"
            }[x]
        )

        failures = st.number_input(
            "Past Class Failures",
            min_value=0,
            max_value=4,
            value=0
        )

        schoolsup = st.selectbox(
            "Extra Educational Support",
            ["yes", "no"]
        )

        famsup = st.selectbox(
            "Family Educational Support",
            ["yes", "no"]
        )

    with col5:

        paid = st.selectbox(
            "Extra Paid Classes",
            ["yes", "no"]
        )

        activities = st.selectbox(
            "Extracurricular Activities",
            ["yes", "no"]
        )

        nursery = st.selectbox(
            "Attended Nursery School",
            ["yes", "no"]
        )

        higher = st.selectbox(
            "Wants Higher Education",
            ["yes", "no"]
        )

        internet = st.selectbox(
            "Internet Access at Home",
            ["yes", "no"]
        )

    with col6:

        romantic = st.selectbox(
            "In a Romantic Relationship",
            ["yes", "no"]
        )

        famrel = st.slider(
            "Family Relationship Quality",
            1, 5, 4
        )

        freetime = st.slider(
            "Free Time After School",
            1, 5, 3
        )

        goout = st.slider(
            "Going Out with Friends",
            1, 5, 3
        )

    st.markdown("---")

    st.markdown("### Lifestyle Information")

    col7, col8, col9 = st.columns(3)

    with col7:

        Dalc = st.slider(
            "Workday Alcohol Consumption",
            1, 5, 1
        )

    with col8:

        Walc = st.slider(
            "Weekend Alcohol Consumption",
            1, 5, 1
        )

    with col9:

        health = st.slider(
            "Current Health Status",
            1, 5, 3
        )

    absences = st.number_input(
        "Number of School Absences",
        min_value=0,
        max_value=100,
        value=0
    )

    G1 = None
    G2 = None

    if include_grades:

        st.markdown("---")

        st.markdown("### Previous Academic Grades")

        grade_col1, grade_col2 = st.columns(2)

        with grade_col1:

            G1 = st.number_input(
                "First Period Grade (G1)",
                min_value=0,
                max_value=20,
                value=10
            )

        with grade_col2:

            G2 = st.number_input(
                "Second Period Grade (G2)",
                min_value=0,
                max_value=20,
                value=10
            )

    student_data = {
        "school": school,
        "sex": sex,
        "age": age,
        "address": address,
        "famsize": famsize,
        "Pstatus": Pstatus,
        "Medu": Medu,
        "Fedu": Fedu,
        "Mjob": Mjob,
        "Fjob": Fjob,
        "reason": reason,
        "guardian": guardian,
        "traveltime": traveltime,
        "studytime": studytime,
        "failures": failures,
        "schoolsup": schoolsup,
        "famsup": famsup,
        "paid": paid,
        "activities": activities,
        "nursery": nursery,
        "higher": higher,
        "internet": internet,
        "romantic": romantic,
        "famrel": famrel,
        "freetime": freetime,
        "goout": goout,
        "Dalc": Dalc,
        "Walc": Walc,
        "health": health,
        "absences": absences
    }

    if include_grades:

        student_data["G1"] = G1
        student_data["G2"] = G2

    return student_data


# ============================================================
# 9. STUDENT PREDICTION PAGE
# ============================================================

if selected_page == "Student Prediction":

    st.title("🎯 Student Performance Prediction")

    st.markdown(
        "Enter the student's information to estimate their final grade."
    )

    information_card(
        "This model uses G1 and G2 along with other student information."
    )

    with st.form("student_prediction_form"):

        student_data = student_input_form(
            include_grades=True
        )

        submitted = st.form_submit_button(
            "🚀 Predict Final Grade",
            width="stretch"
        )

    if submitted:

        try:

            prediction = predict_final_grade(student_data)

            success_card("Prediction Completed Successfully!")

            st.markdown("### Predicted Final Grade")

            metric_col1, metric_col2 = st.columns(2)

            with metric_col1:

                st.metric(
                    "Estimated Final Grade",
                    f"{float(prediction):.2f} / 20"
                )

            with metric_col2:

                if float(prediction) >= 15:
                    performance = "Excellent"
                elif float(prediction) >= 12:
                    performance = "Good"
                elif float(prediction) >= 10:
                    performance = "Average"
                else:
                    performance = "Needs Improvement"

                st.metric(
                    "Performance Category",
                    performance
                )

            disclaimer_card(
                "This is a Machine Learning-based estimate, "
                "not a guaranteed examination result."
            )

        except Exception as error:

            st.error(
                f"Prediction could not be completed: {error}"
            )


# ============================================================
# 10. EARLY PREDICTION PAGE
# ============================================================

if selected_page == "Early Prediction":

    st.title("🔮 Early Student Performance Prediction")

    st.markdown(
        "Estimate student performance before the first and "
        "second period grades are available."
    )

    information_card(
        "This model does not require G1 and G2."
    )

    with st.form("early_prediction_form"):

        student_data = student_input_form(
            include_grades=False
        )

        submitted = st.form_submit_button(
            "🚀 Predict Early Grade",
            width="stretch"
        )

    if submitted:

        try:

            prediction = predict_early_grade(student_data)

            success_card("Prediction Completed Successfully!")

            st.markdown("### Early Predicted Final Grade")

            metric_col1, metric_col2 = st.columns(2)

            with metric_col1:

                st.metric(
                    "Estimated Final Grade",
                    f"{float(prediction):.2f} / 20"
                )

            with metric_col2:

                if float(prediction) >= 15:
                    performance = "Excellent"
                elif float(prediction) >= 12:
                    performance = "Good"
                elif float(prediction) >= 10:
                    performance = "Average"
                else:
                    performance = "Needs Improvement"

                st.metric(
                    "Performance Category",
                    performance
                )

            disclaimer_card(
                "This is a Machine Learning-based estimate, "
                "not a guaranteed examination result."
            )

        except Exception as error:

            st.error(
                f"Early prediction could not be completed: {error}"
            )


# ============================================================
# 11. ANALYTICS DASHBOARD PAGE
# ============================================================

if selected_page == "Analytics Dashboard":

    show_analytics_dashboard()


# ============================================================
# 12. ABOUT NEXORA PAGE
# ============================================================

if selected_page == "About NEXORA":

    st.title("ℹ️ About NEXORA")

    render_html("""
    <div style="
        background:linear-gradient(120deg,#172554,#0F172A);
        border:1px solid #2563EB;
        border-radius:15px;
        padding:25px;
        margin-bottom:25px;
    ">

        <h2 style="
            color:#38BDF8;
            margin-top:0;
        ">
            What is NEXORA?
        </h2>

        <p style="
            color:#CBD5E1;
            line-height:1.8;
            font-size:15px;
        ">
            NEXORA is an AI-powered Student Performance Prediction
            System developed using Python, Data Science and
            Machine Learning.
        </p>

        <p style="
            color:#CBD5E1;
            line-height:1.8;
            font-size:15px;
        ">
            The system analyses student-related information and
            uses trained Machine Learning models to estimate
            their final academic performance.
        </p>

    </div>
    """)

    st.markdown("## Project Objectives")

    objectives = [
        "Analyse student academic and social information.",
        "Identify patterns and relationships in student performance.",
        "Build Machine Learning models for grade prediction.",
        "Provide an interactive interface for student performance estimation.",
        "Present useful insights through a visual analytics dashboard."
    ]

    for objective in objectives:
        st.markdown(f"- {objective}")

    st.markdown("---")

    st.markdown("## Machine Learning Models")

    model_col1, model_col2 = st.columns(2)

    with model_col1:

        render_html("""
        <div style="
            background:#172033;
            border:1px solid #2563EB;
            border-radius:12px;
            padding:20px;
            min-height:190px;
        ">

            <h3 style="color:#38BDF8;">
                🎯 Main Prediction Model
            </h3>

            <p style="color:#CBD5E1;">
                Random Forest Regressor
            </p>

            <h2 style="color:#38BDF8;">
                R² = 0.81
            </h2>

            <p style="color:#94A3B8;font-size:13px;">
                Uses G1, G2 and other student information.
            </p>

        </div>
        """)

    with model_col2:

        render_html("""
        <div style="
            background:#172033;
            border:1px solid #0EA5E9;
            border-radius:12px;
            padding:20px;
            min-height:190px;
        ">

            <h3 style="color:#38BDF8;">
                🔮 Early Prediction Model
            </h3>

            <p style="color:#CBD5E1;">
                Random Forest Regressor
            </p>

            <h2 style="color:#38BDF8;">
                R² = 0.24
            </h2>

            <p style="color:#94A3B8;font-size:13px;">
                Predicts performance without G1 and G2.
            </p>

        </div>
        """)

    st.markdown("---")

    st.markdown("## Dataset Information")

    st.write(
        "NEXORA uses the Student Performance dataset from "
        "the UCI Machine Learning Repository."
    )

    st.markdown("""
    - Dataset: Student Performance (Mathematics)
    - Total Records: 395 students
    - Total Features: 33
    - Target Variable: G3 (Final Grade)
    - Prediction Type: Regression
    """)

    st.markdown("---")

    st.markdown("## Important Disclaimer")

    disclaimer_card(
        "NEXORA provides Machine Learning-based estimates. "
        "Predictions are not guaranteed examination results "
        "and should not be treated as definitive assessments "
        "of a student's abilities."
    )

    st.markdown("---")

    render_html("""
    <div style="
        background:#172033;
        border:1px solid #334155;
        border-radius:12px;
        padding:20px;
        text-align:center;
    ">

        <h2 style="color:#38BDF8;">
            🎓 NEXORA
        </h2>

        <p style="color:#CBD5E1;">
            AI-powered Student Performance Prediction System
        </p>

        <p style="
            color:#64748B;
            font-size:12px;
            margin-bottom:0;
        ">
            Developed using Python, Data Science and Machine Learning.
        </p>

    </div>
    """)


# ============================================================
# END OF NEXORA APPLICATION
# ============================================================