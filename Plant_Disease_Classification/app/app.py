import streamlit as st
from PIL import Image
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0,str(BASE_DIR))

from src.inference import load_model,predict_image,CLASS_NAMES

st.set_page_config(
    page_title="Plant Disease Classification",
    page_icon="🌿",
    layout="centered"
)

@st.cache_resource
def get_model():
    return load_model()


model = get_model()

st.title("🌿 Plant Disease Classification")
st.subheader("AI-powered Tomato Leaf Disease Detection")

with st.sidebar:

    st.header("About the Project")

    st.write(
        "A deep learning application for detecting "
        "diseases in tomato leaves."
    )

    st.subheader("Model Information")

    st.write("Model: Fine-tuned ResNet18")
    st.write("Dataset: PlantVillage")
    st.write("Number of Classes: 6")

    st.metric("Test Accuracy", "98.79%")

    st.subheader("Supported Classes")

    for class_name in CLASS_NAMES:
        st.write(f"- {class_name}")

st.write(
    "Upload a tomato leaf image to identify "
    "whether the plant is healthy or diseased."
)

uploaded_file = st.file_uploader(
    "Upload a tomato leaf image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Leaf Image",
        width=350
    )

    if st.button("Predict Disease"):

        with st.spinner("Analyzing leaf image..."):

            disease, confidence = predict_image(model, image)

        st.success(f"Prediction: {disease}")

        st.metric("Model Confidence", f"{confidence:.2f}%")

        st.progress(confidence / 100)