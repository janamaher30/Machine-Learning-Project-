
import streamlit as st

from numerical.prediction import load_models, predict


st.set_page_config(
    page_title="Student Performance Prediction",
    layout="wide"
)

st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FB;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1150px;
    }

    .hero {
        background: linear-gradient(120deg, #142D4E, #245B83);
        padding: 35px 40px;
        border-radius: 18px;
        color: white;
        margin-bottom: 28px;
    }

    .hero h1 {
        color: white;
        font-size: 32px;
        margin-bottom: 8px;
    }

    .hero p {
        color: #DCEAF5;
        font-size: 16px;
        margin-bottom: 0;
    }

    .section-title {
        color: #183653;
        font-size: 21px;
        font-weight: 700;
        margin-bottom: 5px;
    }

    .section-description {
        color: #718096;
        font-size: 14px;
        margin-bottom: 20px;
    }

    div[data-testid="stForm"] {
        background: white;
        padding: 25px;
        border-radius: 16px;
        border: 1px solid #E4EAF1;
    }

    div[data-testid="stMetric"] {
        background: white;
        padding: 22px;
        border-radius: 15px;
        border: 1px solid #DCE6EF;
    }

    div[data-testid="stFormSubmitButton"] > button {
        background: #176B87;
        color: white;
        border: none;
        border-radius: 9px;
        padding: 12px 25px;
        font-weight: 600;
        width: 100%;
    }

    div[data-testid="stFormSubmitButton"] > button:hover {
        background: #12546B;
        color: white;
    }

    .footer {
        text-align: center;
        color: #94A3B8;
        font-size: 13px;
        padding-top: 30px;
    }
</style>
""", unsafe_allow_html=True)

#LOAD MODELS

@st.cache_resource
def get_models():
    return load_models()

try:
    models = get_models()

except Exception as error:
    st.error(f"Could not load the saved models: {error}")
    st.stop()

#HEADER

st.markdown("""
<div class="hero">
    <h1>Student Performance Prediction</h1>
    <p>
        Machine Learning Dashboard |
        Predict academic performance using trained regression models.
    </p>
</div>
""", unsafe_allow_html=True)

#INPUT SECTION

st.markdown(
    '<div class="section-title">Student Information</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Enter the student details below to generate a prediction.'
    '</div>',
    unsafe_allow_html=True
)

with st.form("prediction_form"):

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("#### Academic Information")

        hours_studied = st.number_input(
            "Hours Studied",
            min_value=0.0,
            value=None,
            placeholder="Enter hours studied",
            step=1.0
        )

        previous_scores = st.number_input(
            "Previous Scores",
            min_value=0.0,
            max_value=100.0,
            value=None,
            placeholder="Enter previous scores",
            step=1.0
        )

        sample_papers = st.number_input(
            "Sample Question Papers Practiced",
            min_value=0,
            value=None,
            placeholder="Enter number of papers",
            step=1
        )

    with col2:

        st.markdown("#### Additional Information")

        extracurricular = st.selectbox(
            "Extracurricular Activities",
            options=["Yes", "No"],
            index=None,
            placeholder="Select an option"
        )

        sleep_hours = st.number_input(
            "Sleep Hours",
            min_value=0.0,
            value=None,
            placeholder="Enter sleep hours",
            step=1.0
        )

        st.markdown("#### Prediction Settings")

        model_choice = st.selectbox(
            "Select Machine Learning Model",
            ["Linear Regression", "KNN"]
        )

    submitted = st.form_submit_button(
        "Generate Prediction"
    )

#PREDICTION

if submitted:

    #validate all required inputs
    if (
        hours_studied is None
        or previous_scores is None
        or sample_papers is None
        or sleep_hours is None
        or extracurricular is None
    ):

        st.warning(
            "Please fill in all student information before predicting."
        )

    else:

        input_data = {
            "Hours Studied": hours_studied,
            "Previous Scores": previous_scores,
            "Extracurricular Activities": (
                1 if extracurricular == "Yes" else 0
            ),
            "Sleep Hours": sleep_hours,
            "Sample Question Papers Practiced": sample_papers
        }

        model_key = (
            "linear_regression"
            if model_choice == "Linear Regression"
            else "knn"
        )

        try:

            result = predict(
                input_data,
                model_key,
                models
            )

            st.markdown("---")

            st.markdown(
                '<div class="section-title">Prediction Results</div>',
                unsafe_allow_html=True
            )

            result_col1, result_col2 = st.columns(2)

            with result_col1:

                st.metric(
                    label="Predicted Performance Index",
                    value=f"{result['prediction']:.2f}"
                )

            with result_col2:

                st.metric(
                    label="Selected Model",
                    value=model_choice
                )

            st.success("Prediction generated successfully.")

        except Exception as error:

            st.error(f"Prediction failed: {error}")

