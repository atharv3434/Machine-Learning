
import streamlit as st
import pandas as pd
import pickle

from sklearn.datasets import load_breast_cancer

# Page configuration
st.set_page_config(
    page_title="ML Classification App",
    page_icon="🤖",
    layout="wide"
)

# Load dataset feature names
data = load_breast_cancer()
feature_names = data.feature_names
target_names = data.target_names

# Load trained models
@st.cache_resource
def load_models():
    with open("classification_models.pkl", "rb") as file:
        models = pickle.load(file)
    return models

models = load_models()

# Application title
st.title("🤖 Machine Learning Classification App")

st.subheader("Breast Cancer Prediction System")

st.write(
    "This application predicts breast cancer classification "
    "using Logistic Regression, SVC and Decision Tree."
)

st.divider()

# Sidebar
st.sidebar.header("Select Model")

selected_model = st.sidebar.selectbox(
    "Choose Classification Model",
    list(models.keys())
)

st.sidebar.success("Model loaded successfully!")

# Input section
st.header("Enter Patient Measurements")

st.write("Enter the 30 feature values below.")

# Create input fields
input_values = {}

with st.form("prediction_form"):

    cols = st.columns(3)

    for i, feature in enumerate(feature_names):

        with cols[i % 3]:
            input_values[feature] = st.number_input(
                feature,
                value=float(data.data[:, i].mean()),
                format="%.5f"
            )

    submit = st.form_submit_button("Predict")

# Prediction
if submit:

    input_df = pd.DataFrame(
        [input_values],
        columns=feature_names
    )

    # Selected model prediction
    model = models[selected_model]

    prediction = model.predict(input_df)[0]

    st.divider()

    st.header("Prediction Result")

    if prediction == 0:
        st.error("Prediction: Malignant")
    else:
        st.success("Prediction: Benign")

    st.write("Selected Model:", selected_model)

    # Show all model predictions
    st.subheader("Comparison of All Models")

    results = []

    for name, model in models.items():

        pred = model.predict(input_df)[0]

        results.append({
            "Model": name,
            "Prediction": target_names[pred]
        })

    results_df = pd.DataFrame(results)

    st.dataframe(
        results_df,
        use_container_width=True
    )

    st.info(
        "This application is for educational purposes "
        "and is not a medical diagnostic tool."
    )
