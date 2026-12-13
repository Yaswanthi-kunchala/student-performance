# STREAMLIT FRONTEND

import streamlit as st
import pandas as pd
import joblib


st.set_page_config(
    page_title="best_regression_model.pkl",
    page_icon="🎓",
    layout="wide"
)


# 2. LOAD TRAINED MODEL

import os
import joblib
import streamlit as st

@st.cache_resource
def load_model():

    model_path = os.path.join(
        os.path.dirname(__file__),
        "model",
        "student_regression_model.pkl"
    )

    model = joblib.load(model_path)

    return model

model = load_model()


# 3. APPLICATION TITLE


st.title("🎓 Student Final Marks Prediction")

st.write(
    "Enter the student's details below to predict "
    "their final mathematics grade."
)

st.info(
    "This application predicts final grades on a "
    "scale of 0 to 20 using a trained regression model."
)

# 4. CREATE INPUT FORM


with st.form("student_prediction_form"):

    # PERSONAL INFORMATION
   
    st.header("1. Personal Information")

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

    with col2:

        address = st.selectbox(
            "Address",
            ["U", "R"]
        )

        famsize = st.selectbox(
            "Family Size",
            ["GT3", "LE3"]
        )

        Pstatus = st.selectbox(
            "Parents' Cohabitation Status",
            ["T", "A"]
        )

    with col3:

        guardian = st.selectbox(
            "Guardian",
            ["mother", "father", "other"]
        )

        reason = st.selectbox(
            "Reason for Choosing School",
            ["course", "home", "reputation", "other"]
        )


    # FAMILY INFORMATION
 

    st.divider()

    st.header("2. Family Information")

    col1, col2 = st.columns(2)

    with col1:

        Medu = st.selectbox(
            "Mother's Education",
            [0, 1, 2, 3, 4]
        )

        Mjob = st.selectbox(
            "Mother's Job",
            ["teacher", "health", "services", "at_home", "other"]
        )

    with col2:

        Fedu = st.selectbox(
            "Father's Education",
            [0, 1, 2, 3, 4]
        )

        Fjob = st.selectbox(
            "Father's Job",
            ["teacher", "health", "services", "at_home", "other"]
        )

    # ACADEMIC INFORMATION

    st.divider()

    st.header("3. Academic Information")

    col1, col2, col3 = st.columns(3)

    with col1:

        traveltime = st.selectbox(
            "Travel Time",
            [1, 2, 3, 4]
        )

        studytime = st.selectbox(
            "Weekly Study Time",
            [1, 2, 3, 4]
        )

        failures = st.selectbox(
            "Past Class Failures",
            [0, 1, 2, 3]
        )

    with col2:

        schoolsup = st.selectbox(
            "School Support",
            ["yes", "no"]
        )

        famsup = st.selectbox(
            "Family Support",
            ["yes", "no"]
        )

        paid = st.selectbox(
            "Extra Paid Classes",
            ["yes", "no"]
        )

    with col3:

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
        "Internet Access",
        ["yes", "no"]
    )

    romantic = st.selectbox(
        "In a Romantic Relationship",
        ["yes", "no"]
    )


    # --------------------------------------
    # LIFESTYLE INFORMATION
    # --------------------------------------

    st.divider()

    st.header("4. Lifestyle Information")

    col1, col2, col3 = st.columns(3)

    with col1:

        famrel = st.slider(
            "Family Relationship Quality",
            min_value=1,
            max_value=5,
            value=4
        )

        freetime = st.slider(
            "Free Time",
            min_value=1,
            max_value=5,
            value=3
        )

        goout = st.slider(
            "Going Out with Friends",
            min_value=1,
            max_value=5,
            value=3
        )

    with col2:

        Dalc = st.slider(
            "Workday Alcohol Consumption",
            min_value=1,
            max_value=5,
            value=1
        )

        Walc = st.slider(
            "Weekend Alcohol Consumption",
            min_value=1,
            max_value=5,
            value=2
        )

        health = st.slider(
            "Current Health Status",
            min_value=1,
            max_value=5,
            value=4
        )

    with col3:

        absences = st.number_input(
            "Number of School Absences",
            min_value=0,
            max_value=100,
            value=2
        )


    # --------------------------------------
    # SUBMIT BUTTON
    # --------------------------------------

    st.divider()

    submitted = st.form_submit_button(
        "🔍 Predict Final Marks",
        use_container_width=True
    )


# ==========================================
# 5. PREDICTION
# ==========================================

if submitted:

    # Create DataFrame from user inputs

    new_student = pd.DataFrame([{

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

    }])


    # PREDICT USING TRAINED MODEL
   

    prediction = model.predict(new_student)[0]

    # DISPLAY PREDICTION
  

    st.divider()

    st.header("5. Prediction Result")

    st.metric(
        label="Predicted Final Mathematics Grade",
        value=f"{prediction:.2f} / 20"
    )

    if 0 <= prediction <= 20:

        st.success(
            "Student marks prediction generated successfully!"
        )

    else:

        st.warning(
            "The predicted grade is outside the expected "
            "0–20 range. Interpret this result carefully."
        )

    # DISPLAY INPUT DETAILS

    st.subheader("Student Details")

    st.dataframe(
        new_student,
        use_container_width=True
    )


    # DISPLAY ADDITIONAL INFORMATION
  

    st.caption(
        "Note: This is a machine learning estimate, "
        "not an official examination result."
    )