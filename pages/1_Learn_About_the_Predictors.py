import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="About the Predictors",
    page_icon="🌿",
    layout="wide"
)

st.title("Learn About the Environmental Predictors")

st.write("""
This machine learning prototype uses environmental variables
to predict the relative abundance of bacterial genera in
(freshwater) ecosystems. This page will explain the
significance of each predictor.
""")

st.divider()

st.header("Total Nitrogen")

st.write("""
Total nitrogen measures the combined concentration of
different forms of nitrogen present in the water. Nitrogen is an essential nutrient for ecosystem growth.
Changes in nitrogen availability can influence bacterial
metabolism and nutrient cycling, therefore changing the microbial composition. """)

st.divider()
st.header("Chlorophyll")

st.write("""
Chlorophyll concentration is a commonly used indicator for phytoplankton.
Phytoplankton can influence microbial composition by releasing organic compounds. """)

st.divider()

st.header("Water Depth")

st.write("""
Water depth influences other environmental conditions such as
light availability, temperature, oxygen concentration,
and nutrient distribution. 
The combination of changes in these conditions can create ecological niches that may favor some bacteria genera over others.
""")

st.divider()

st.header("Predictor Ranges")

modelPath = Path(__file__).resolve().parent.parent / "microbial_model.pkl"
modelData = joblib.load(modelPath)

ranges = modelData["ranges"]
features = modelData["features"]

st.write("""
The following table displays the environmental conditions
represented in the original training dataset.
""")

st.dataframe(ranges[features].T)

st.divider()

st.header("Relative Predictor Importance")

st.bar_chart(
    modelData["importance"],
    color="#A7C957"
)

st.write("""
Feature importance describes how much each environmental
predictor contributes to the Random Forest model's
predictions.

However, greater feature importance does not necessarily
indicate a relationship between an environmental
variable and bacterial abundance.
""")
