<<<<<<< HEAD
import streamlit as st
from numerical.prediction import load_models, predict
st.set_page_config(page_title="ML prediction System", page_icon="🤖", layout="wide")
@st.cache_resource
def get_numerical_models():
    return load_models()
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@500;600;700&display=swap');
    /* Main Background */
    .stApp {
        background-color: #F8F7F4;
        font-family: 'Inter', sans-serif;
        color: #29252F;
    }
    /* Hide Streamlit Header Background */
    header[data-testid="stHeader"] {
        background: transparent;
    }
    /* Main Titles */
    h1, h2, h3 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: #29252F;
    }
    /* Buttons */
    .stButton button,
    [data-testid="stFormSubmitButton"] button {
        background-color: #9B7EDE;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 22px;
        font-weight: 600;
        transition: 0.3s ease;
    }

    .stButton button:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        background-color: #8063C0;
        color: white;
        transform: translateY(-2px);
    }
        /* Hero Section */
    .hero {
        background: linear-gradient(120deg, #EEE8F8, #F8F7F4);
        padding: 48px 42px;
        border-radius: 22px;
        border: 1px solid #E8DFF4;
        margin-bottom: 35px;
    }
    .hero-label {
        color: #8A6BC3;
        font-size: 13px;
        font-weight: 700;
        letter-spacing: 2px;
        text-transform: uppercase;
    }
    .hero h1 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 42px;
        line-height: 1.2;
        margin: 18px 0 12px;
        color: #29252F;
    }
    .hero p {
        color: #716B79;
        font-size: 16px;
        line-height: 1.8;
        max-width: 650px;
    }
    .hero-highlight {
        color: #9B7EDE;
    }
    /* Section Heading */
    .section-heading {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 25px;
        font-weight: 700;
        color: #29252F;
        margin-bottom: 6px;
    }
    .section-description {
        color: #817B88;
        font-size: 14px;
        margin-bottom: 25px;
    }
    /* Feature Cards */
    .feature-card {
        background: #FFFFFF;
        border: 1px solid #EAE4F1;
        border-radius: 18px;
        padding: 25px;
        min-height: 225px;
        transition: all 0.3s ease;
    }
    .feature-card:hover {
        transform: translateY(-6px);
        border-color: #BBA5E7;
        box-shadow: 0 10px 25px rgba(155, 126, 222, 0.12);
    }
    .card-icon {
        font-size: 30px;
        margin-bottom: 18px;
    }
    .feature-card h3 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 20px;
        color: #7659AC;
        margin-bottom: 12px;
    }
    .feature-card p {
        color: #77717E;
        font-size: 14px;
        line-height: 1.7;
    }
    /* Sidebar Branding */
    .sidebar-brand {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 25px;
        font-weight: 700;
        color: #7659AC;
        margin-bottom: 5px;
    }
    .sidebar-subtitle {
        color: #817B88;
        font-size: 12px;
        margin-bottom: 25px;
    }
    .sidebar-label {
        color: #9B7EDE;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.5px;
        margin-bottom: 12px;
=======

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
>>>>>>> b54a7c9c289c815c4eb5fc04e9abac3185fb29f7
    }
</style>
""", unsafe_allow_html=True)

<<<<<<< HEAD
st.sidebar.markdown("""
<div class="sidebar-brand">ML Studio</div>
<div class="sidebar-subtitle">
    Intelligent Prediction Platform
</div>
<div class="sidebar-label">MAIN MENU</div>
""", unsafe_allow_html=True)
st.sidebar.divider()
page = st.sidebar.radio(
    "Navigation",["Home","Numerical Regression","Image Classification","Text Sentiment Analysis"
    ],
    label_visibility="collapsed"
)
st.sidebar.divider()

if page == "Home":
    st.markdown("""
    <div class="hero">
        <div class="hero-label">MACHINE LEARNING PLATFORM</div>
        <h1>
            Explore the World of
            <span class="hero-highlight">Machine Learning.</span>
        </h1>
        <p>
            An interactive platform that brings different machine learning models together. Explore, experiment, and generate predictions through numerical, image, and text-based data.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # Models Section
    st.markdown(
        '<div class="section-heading">Explore Our Models</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="section-description">'
        'Choose a machine learning task to get started.'
        '</div>',
        unsafe_allow_html=True
    )
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">📊</div>
            <h3>Numerical Regression</h3>
            <p>
                Predict student performance using numerical features and trained regression models.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">🌸</div>
            <h3>Image Classification</h3>
            <p>
                Upload flower images and classify them into five different categories using deep learning.
            </p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="feature-card">
            <div class="card-icon">💬</div>
            <h3>Text Sentiment Analysis</h3>
            <p>
                Analyze movie reviews and identify whether their sentiment is positive or negative.
            </p>
        </div>
        """, unsafe_allow_html=True)


elif page == "Numerical Regression":
    st.title("📊 Numerical Regression")
    st.write("Enter the student's information to predict their Performance Index.")
    models = get_numerical_models()
    with st.form("numerical_prediction_form"):
        st.subheader("Student Information")
        col1, col2 = st.columns(2)
        with col1:
            hours_studied = st.number_input(
                "Hours Studied", min_value=0.0, value=5.0
            )
            previous_scores = st.number_input(
                "Previous Scores", min_value=0.0, value=75.0
            )
            extracurricular = st.selectbox(
                "Extracurricular Activities", ["Yes", "No"]
            )
        with col2:
            sleep_hours = st.number_input(
                "Sleep Hours", min_value=0.0, value=7.0
            )
            sample_papers = st.number_input(
                "Sample Question Papers Practiced",min_value=0, value=4
            )
        selected_model = st.selectbox(
            "Choose Prediction Model",
            ["Linear Regression", "KNN Regression"]
        )
        submitted = st.form_submit_button(
            "Predict Performance",
            use_container_width=True
        )
    if submitted:
=======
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

>>>>>>> b54a7c9c289c815c4eb5fc04e9abac3185fb29f7
        input_data = {
            "Hours Studied": hours_studied,
            "Previous Scores": previous_scores,
            "Extracurricular Activities": (
                1 if extracurricular == "Yes" else 0
            ),
            "Sleep Hours": sleep_hours,
            "Sample Question Papers Practiced": sample_papers
        }
<<<<<<< HEAD
        model_name = (
            "linear_regression"
            if selected_model == "Linear Regression"
            else "knn"
        )
        try:
            result = predict(input_data, model_name, models)
            st.success("Prediction completed successfully!")
            st.metric(
                label="Predicted Performance Index",
                value=f"{result['prediction']:.2f}"
            )
        except (ValueError, TypeError) as error:
            st.error(str(error))

elif page == "Image Classification":
    st.title("🌸 Image Classification")
    st.info("Image classification interface will be added here.")
elif page == "Text Sentiment Analysis":
    st.title("💬 Text Sentiment Analysis")
    st.info("Text sentiment analysis interface will be added here.")
=======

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

>>>>>>> b54a7c9c289c815c4eb5fc04e9abac3185fb29f7
