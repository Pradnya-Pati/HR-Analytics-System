import streamlit as st
import pandas as pd
import plotly.express as px
from fpdf import FPDF

from utils.prediction import predict_attrition

from utils.database import (
    save_prediction,
    fetch_predictions,
    delete_prediction,
    update_prediction
)

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="HR Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

/* Main Background */

.stApp {
    background-color: #f1f5f9;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #1e293b;
}

/* Sidebar Text */

[data-testid="stSidebar"] * {
    color: white;
}

/* Main Heading */

.main-title {
    text-align: center;
    color: #0f172a;
    font-size: 48px;
    font-weight: bold;
}

.sub-title {
    text-align: center;
    color: #475569;
    font-size: 22px;
}

/* KPI Cards */

div[data-testid="metric-container"] {
    background-color: white;
    border: 1px solid #cbd5e1;
    padding: 20px;
    border-radius: 15px;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.1);
}

/* Buttons */

.stButton button {
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    border: none;
    height: 45px;
    width: 100%;
    font-size: 16px;
}

.stButton button:hover {
    background-color: #1d4ed8;
    color: white;
}

/* Info Box */

.custom-box {
    background-color: white;
    padding: 25px;
    border-radius: 15px;
    border: 1px solid #cbd5e1;
    box-shadow: 0px 4px 10px rgba(0,0,0,0.08);
}

</style>
""", unsafe_allow_html=True)

# =========================
# SIDEBAR
# =========================

st.sidebar.title("HR Analytics System")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Prediction",
        "History",
        "Analytics"
    ]
)

# =========================
# DASHBOARD PAGE
# =========================

if page == "Dashboard":

    st.markdown("""
    <div class="main-title">
    📊 Employee Attrition Dashboard
    </div>

    <div class="sub-title">
    AI-Powered HR Analytics & Workforce Insights System
    </div>

    <br>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="Employees",
            value="1470"
        )

    with col2:
        st.metric(
            label="Attrition Rate",
            value="16%"
        )

    with col3:
        st.metric(
            label="Departments",
            value="3"
        )

    st.markdown("---")

    st.markdown("""
    <div class="custom-box">

    <h3 style="color:#0f172a;">
    💡 HR Insights
    </h3>

    <p style="color:#475569; font-size:17px;">
    High overtime and low job satisfaction are major reasons
    for employee attrition. HR teams can reduce employee turnover
    through better engagement, compensation strategies, and
    work-life balance initiatives.
    </p>

    </div>
    """, unsafe_allow_html=True)

# =========================
# PREDICTION PAGE
# =========================

elif page == "Prediction":

    st.title("🔍 Employee Attrition Prediction")

    employee_number = st.number_input(
        "Employee Number",
        min_value=1,
        step=1
    )

    age = st.slider(
        "Age",
        18,
        60,
        30
    )

    department = st.selectbox(
        "Department",
        [
            "Sales",
            "Research & Development",
            "Human Resources"
        ]
    )

    monthly_income = st.number_input(
        "Monthly Income",
        10000,
        200000,
        40000
    )

    overtime = st.selectbox(
        "OverTime",
        ["Yes", "No"]
    )

    job_satisfaction = st.slider(
        "Job Satisfaction",
        1,
        4,
        2
    )

    if st.button("Predict Attrition"):

        prediction, risk_score = predict_attrition(
            age,
            monthly_income,
            overtime,
            job_satisfaction
        )

        if prediction == "Likely to Leave":

            st.error(
                f"Prediction: {prediction}"
            )

        else:

            st.success(
                f"Prediction: {prediction}"
            )

        st.warning(
            f"Attrition Risk Score: {risk_score}%"
        )

        save_prediction(
            employee_number,
            age,
            department,
            monthly_income,
            overtime,
            job_satisfaction,
            prediction,
            risk_score
        )

        st.subheader("AI Recommendation")

        if prediction == "Likely to Leave":

            st.info("""
            Suggested Actions:
            - Improve work-life balance
            - Offer salary hike
            - Discuss career growth
            - Reduce overtime pressure
            """)

        else:

            st.success("""
            Employee appears stable.
            Continue engagement activities.
            """)

# =========================
# HISTORY PAGE
# =========================

elif page == "History":

    st.title("📁 Employee Prediction History")

    records = fetch_predictions()

    if records:

        history_df = pd.DataFrame(
            records,
            columns=[
                "ID",
                "Employee Number",
                "Age",
                "Department",
                "Monthly Income",
                "OverTime",
                "Job Satisfaction",
                "Prediction",
                "Risk Score"
            ]
        )

        search_emp = st.text_input(
            "🔍 Search Employee Number"
        )

        if search_emp != "":

            history_df = history_df[
                history_df["Employee Number"].astype(str).str.contains(
                    search_emp
                )
            ]

        st.dataframe(
            history_df,
            use_container_width=True
        )

        # PDF EXPORT

        st.subheader(
            "Export Prediction Report"
        )

        if st.button(
            "Generate PDF Report"
        ):

            pdf = FPDF()

            pdf.add_page()

            pdf.set_font(
                "Arial",
                size=12
            )

            pdf.cell(
                200,
                10,
                txt="Employee Attrition Report",
                ln=True,
                align='C'
            )

            pdf.ln(10)

            for index, row in history_df.iterrows():

                pdf.cell(
                    200,
                    10,
                    txt=f"Employee Number: {row['Employee Number']} | "
                        f"Prediction: {row['Prediction']} | "
                        f"Risk Score: {row['Risk Score']}%",
                    ln=True
                )

            pdf.output(
                "employee_report.pdf"
            )

            with open(
                "employee_report.pdf",
                "rb"
            ) as pdf_file:

                st.download_button(
                    label="Download PDF Report",
                    data=pdf_file,
                    file_name="employee_report.pdf",
                    mime="application/pdf"
                )

        # DELETE RECORD

        st.subheader(
            "Delete Employee Record"
        )

        delete_id = st.number_input(
            "Enter Record ID to Delete",
            min_value=1,
            step=1
        )

        if st.button(
            "Delete Record"
        ):

            delete_prediction(delete_id)

            st.success(
                f"Record {delete_id} deleted successfully."
            )

            st.rerun()

        # EDIT RECORD

        st.subheader(
            "Edit Employee Record"
        )

        edit_id = st.number_input(
            "Enter Record ID to Edit",
            min_value=1,
            step=1
        )

        edit_employee_number = st.number_input(
            "Employee Number",
            min_value=1,
            step=1,
            key="edit_emp"
        )

        edit_age = st.slider(
            "Edit Age",
            18,
            60,
            30
        )

        edit_department = st.selectbox(
            "Edit Department",
            [
                "Sales",
                "Research & Development",
                "Human Resources"
            ]
        )

        edit_income = st.number_input(
            "Edit Monthly Income",
            10000,
            200000,
            40000
        )

        edit_overtime = st.selectbox(
            "Edit OverTime",
            ["Yes", "No"]
        )

        edit_job_satisfaction = st.slider(
            "Edit Job Satisfaction",
            1,
            4,
            2
        )

        if st.button(
            "Update Record"
        ):

            update_prediction(
                edit_id,
                edit_employee_number,
                edit_age,
                edit_department,
                edit_income,
                edit_overtime,
                edit_job_satisfaction
            )

            st.success(
                "Record updated successfully."
            )

            st.rerun()

    else:

        st.warning(
            "No prediction history found."
        )

# =========================
# ANALYTICS PAGE
# =========================

elif page == "Analytics":

    st.title("📈 HR Analytics Dashboard")

    records = fetch_predictions()

    if records:

        analytics_df = pd.DataFrame(
            records,
            columns=[
                "ID",
                "Employee Number",
                "Age",
                "Department",
                "Monthly Income",
                "OverTime",
                "Job Satisfaction",
                "Prediction",
                "Risk Score"
            ]
        )

        st.subheader(
            "Department-wise Attrition"
        )

        dept_chart = px.histogram(
            analytics_df,
            x="Department",
            color="Prediction",
            barmode="group"
        )

        st.plotly_chart(
            dept_chart,
            use_container_width=True
        )

        st.subheader(
            "Salary vs Risk Score"
        )

        salary_chart = px.scatter(
            analytics_df,
            x="Monthly Income",
            y="Risk Score",
            color="Prediction",
            hover_data=["Employee Number"]
        )

        st.plotly_chart(
            salary_chart,
            use_container_width=True
        )

    else:

        st.warning(
            "No analytics data available."
        )