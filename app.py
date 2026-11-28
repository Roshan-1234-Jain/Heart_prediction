
# import streamlit as st
# import pandas as pd
# import joblib
# import requests

# expected_columns = joblib.load("columns.pkl")
# print(expected_columns)
# scaler = joblib.load("scaler.pkl")
# model = joblib.load("model_KNN.pkl")

# st.title("Heart stroke prediction by Roshan")
# st.markdown("provide the following details")

# # Collect user input
# age = st.slider("Age", 18, 100, 40)
# sex = st.selectbox("Sex", ["M", "F"])
# chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
# resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
# cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
# fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0, 1])
# resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
# max_hr = st.slider("Max Heart Rate", 60, 220, 150)
# exercise_angina = st.selectbox("Exercise-Induced Angina", ["Y", "N"])
# oldpeak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)
# st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

# # When Predict is clicked
# if st.button("Predict"):

#     raw_input = {
#         'Age': age,
#         'RestingBP': resting_bp,
#         'Cholesterol': cholesterol,
#         'FastingBS': fasting_bs,
#         'MaxHR': max_hr,
#         'Oldpeak': oldpeak,
#         'Sex_' + sex: 1,
#         'ChestPainType_' + chest_pain: 1,
#         'RestingECG_' + resting_ecg: 1,
#         'ExerciseAngina_' + exercise_angina: 1,
#         'ST_Slope_' + st_slope: 1
#     }

#     input_df = pd.DataFrame([raw_input])

#     # Fill missing columns
#     for col in expected_columns:
#         if col not in input_df.columns:
#             input_df[col] = 0

#     input_df = input_df[expected_columns]

#     # Scale input
#     scaled_input = scaler.transform(input_df)

#     # Prediction
#     prediction = model.predict(scaled_input)[0]

#     # Show result
#     if prediction == 1:
#         result = "High risk of heart disease"
#         st.error("⚠️ High Risk of Heart Disease")
#     else:
#         result = "Low risk of heart disease"
#         st.success("✅ Low Risk of Heart Disease")

#     # API call
#     data = {
#         "age": age,
#         "sex": sex,
#         "chest_pain": chest_pain,
#         "resting_bp": resting_bp,
#         "cholesterol": cholesterol,
#         "fasting_bs": fasting_bs,
#         "resting_ecg": resting_ecg,
#         "max_hr": max_hr,
#         "exercise_angina": exercise_angina,
#         "oldpeak": oldpeak,
#         "st_slope": st_slope,
#         "prediction": int(prediction),
#         "result": result
#     }

#     try:
#         response = requests.post(
#             "http://127.0.0.1:5000/predict",
#             json=data,
#             timeout=10
#         )

#         if response.status_code == 200:
#             st.success("Data saved successfully in MySQL!")
#             st.write(response.json())
#         else:
#             st.error("API Error")
#             st.write(response.status_code)
#             st.write(response.text)

#     except requests.exceptions.RequestException as e:
#         st.error(f"Connection Error: {e}")


import streamlit as st
import pandas as pd
import joblib
import requests

# Page Configuration
st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="wide"
)

# Load PKL Files
expected_columns = joblib.load("columns.pkl")
scaler = joblib.load("scaler.pkl")
model = joblib.load("model_KNN.pkl")

# CSS Designing
st.markdown("""
<style>

.stApp {
    background-color: #f4f7fb;
}

.main-title {
    color: #123456;
    font-size: 36px;
    font-weight: bold;
    text-align: center;
}

.subtitle {
    color: #64748b;
    text-align: center;
    font-size: 16px;
}

[data-testid="stSidebar"] {
    background-color: #e5eff9;
}

.stButton button {
    background-color: #1769aa;
    color: white;
    width: 100%;
    height: 48px;
    border-radius: 10px;
    border: none;
    font-size: 18px;
    font-weight: bold;
}

.stButton button:hover {
    background-color: #104d80;
    color: white;
}

div[data-testid="stVerticalBlockBorderWrapper"] {
    background-color: white;
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)


# Sidebar
with st.sidebar:
    st.title("❤️ Heart Health")
    st.markdown("---")
    st.subheader("Navigation")
    st.write("🏠 Home")
    st.write("🩺 Heart Prediction")
    st.write("📊 Prediction History")
    st.markdown("---")
    st.info("Machine Learning Model: KNN")
    st.caption("Developed by Roshan")


# Main Heading
st.markdown(
    '<div class="main-title">Heart Disease Prediction System</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Enter patient details to predict heart disease risk</div>',
    unsafe_allow_html=True
)

st.write("")

# Patient Details Section
st.subheader("🧑 Patient Information")

with st.container(border=True):

    col1, col2 = st.columns(2)

    with col1:
        age = st.slider("Age", 18, 100, 40)

        sex = st.selectbox(
            "Sex",
            ["M", "F"]
        )

        chest_pain = st.selectbox(
            "Chest Pain Type",
            ["ATA", "NAP", "TA", "ASY"]
        )

        resting_bp = st.number_input(
            "Resting Blood Pressure (mm Hg)",
            80, 200, 120
        )

        cholesterol = st.number_input(
            "Cholesterol (mg/dL)",
            100, 600, 200
        )

    with col2:
        fasting_bs = st.selectbox(
            "Fasting Blood Sugar > 120 mg/dL",
            [0, 1]
        )

        resting_ecg = st.selectbox(
            "Resting ECG",
            ["Normal", "ST", "LVH"]
        )

        max_hr = st.slider(
            "Maximum Heart Rate",
            60, 220, 150
        )

        exercise_angina = st.selectbox(
            "Exercise-Induced Angina",
            ["Y", "N"]
        )

        oldpeak = st.slider(
            "Oldpeak (ST Depression)",
            0.0, 6.0, 1.0
        )

        st_slope = st.selectbox(
            "ST Slope",
            ["Up", "Flat", "Down"]
        )


# Prediction Button
st.write("")

if st.button("🔍 Predict Heart Disease Risk"):

    # Create Raw Input
    raw_input = {
        'Age': age,
        'RestingBP': resting_bp,
        'Cholesterol': cholesterol,
        'FastingBS': fasting_bs,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        'Sex_' + sex: 1,
        'ChestPainType_' + chest_pain: 1,
        'RestingECG_' + resting_ecg: 1,
        'ExerciseAngina_' + exercise_angina: 1,
        'ST_Slope_' + st_slope: 1
    }

    # Create DataFrame
    input_df = pd.DataFrame([raw_input])

    # Fill Missing Columns
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    # Arrange Columns
    input_df = input_df[expected_columns]

    # Scaling
    scaled_input = scaler.transform(input_df)

    # Prediction
    prediction = model.predict(scaled_input)[0]

    # Display Result
    st.subheader("📊 Prediction Result")

    if prediction == 1:
        result = "High risk of heart disease"

        st.markdown("""
        <div style="
            background-color:#ffe5e5;
            padding:25px;
            border-radius:12px;
            border-left:6px solid #dc2626;
            text-align:center;">
            <h2 style="color:#b91c1c;">⚠️ High Risk</h2>
            <p style="color:#7f1d1d;">
                The model predicts a high risk of heart disease.
            </p>
        </div>
        """, unsafe_allow_html=True)

    else:
        result = "Low risk of heart disease"

        st.markdown("""
        <div style="
            background-color:#dcfce7;
            padding:25px;
            border-radius:12px;
            border-left:6px solid #16a34a;
            text-align:center;">
            <h2 style="color:#15803d;">✅ Low Risk</h2>
            <p style="color:#166534;">
                The model predicts a low risk of heart disease.
            </p>
        </div>
        """, unsafe_allow_html=True)

    # API Data
    data = {
        "age": age,
        "sex": sex,
        "chest_pain": chest_pain,
        "resting_bp": resting_bp,
        "cholesterol": cholesterol,
        "fasting_bs": fasting_bs,
        "resting_ecg": resting_ecg,
        "max_hr": max_hr,
        "exercise_angina": exercise_angina,
        "oldpeak": oldpeak,
        "st_slope": st_slope,
        "prediction": int(prediction),
        "result": result
    }

    # Send Data to Flask API
    try:
        response = requests.post(
            "http://127.0.0.1:5000/predict",
            json=data,
            timeout=10
        )

        if response.status_code == 200:
            st.success("✅ Data saved successfully in MySQL!")
        else:
            st.error("API Error")
            st.write(response.status_code)
            st.write(response.text)

    except requests.exceptions.RequestException as e:
        st.error(f"Connection Error: {e}")


# Footer
st.markdown("---")
st.caption(
    "Heart Disease Prediction System | Developed by Roshan | "
    "This ML prediction is not a medical diagnosis."
)

# mmmmmmmmmmmmmmmmmmmmmmdfghjhsa