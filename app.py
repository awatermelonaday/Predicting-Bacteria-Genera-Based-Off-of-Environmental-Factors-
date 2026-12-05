import streamlit as st

st.set_page_config(page_title="Predicting Bacteria Genera Based Off of Environmental Factors",page_icon="🦠🧬",layout="wide")

# Website Font and Styling
st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Comic+Neue:wght@400;700&display=swap');

html, body, .stApp, p, label, button, input, textarea,
[data-testid="stMarkdownContainer"] {
    font-family: "Comic Sans MS", "Comic Neue", "Chalkboard SE", sans-serif !important;
}

h1, h2, h3, h4, h5, h6,
h1 span, h2 span, h3 span {
    font-family: "Impact", "Arial Black", sans-serif !important;
    color: #B5D65C !important;
    letter-spacing: 1px;
}

</style>
""", unsafe_allow_html=True)

st.caption("Machine Learning Prototype Project Created Using Samples from a Public Dataset From Thames River,Lake Erie, and Lake Saint Clair in an Effort to Make Bacterial Analysis Easier")
st.title("Predicting Bacteria Genera Based Off of Environmental Factors")

import pandas as pd
import numpy as np
import joblib
import plotly.express as px

# Graph Color Palette
Colors = [
    "#A3C94B",
    "#708238",
    "#B5C99A",
    "#8B5E34",
    "#C4A484",
    "#556B2F",
    "#D4E157",
    "#A98467",
    "#87A96B",
    "#C2B280",
    "#6B8E23",
    "#B08968",
    "#DDE5B6",
    "#A7C957",
    "#DDB892"
]

modelData = joblib.load("microbial_model.pkl")
st.success("Welcome!")

## Interactive Buttons Section
model = modelData["model"]
features = modelData["features"]
genera = modelData["genera"]
ranges = modelData["ranges"]
importance = modelData["importance"]

# Synchronize sliders and manual inputs
def syncInputs(source, target):
    st.session_state[target] = st.session_state[source]

def environmentalInput(feature, prefix):

    minimum = float(ranges.loc["min", feature])
    maximum = float(ranges.loc["max", feature])
    median = float(ranges.loc["median", feature])

    sliderKey = f"{prefix}_{feature}_slider"
    numberKey = f"{prefix}_{feature}_number"

    if sliderKey not in st.session_state:
        st.session_state[sliderKey] = median

    if numberKey not in st.session_state:
        st.session_state[numberKey] = median

    st.write(feature)

    left, right = st.columns([3, 1])

    if minimum == maximum:
        right.number_input(
            feature,
            value=minimum,
            disabled=True,
            key=numberKey,
            label_visibility="collapsed"
        )
        return minimum

    step = 0.001

    left.slider(
        feature,
        min_value=minimum,
        max_value=maximum,
        step=step,
        key=sliderKey,
        format="%.3f",
        label_visibility="collapsed",
        on_change=syncInputs,
        args=(sliderKey, numberKey)
    )

    right.number_input(
        feature,
        min_value=minimum,
        max_value=maximum,
        step=step,
        format="%.3f",
        key=numberKey,
        label_visibility="collapsed",
        on_change=syncInputs,
        args=(numberKey, sliderKey)
    )

    return st.session_state[numberKey]


st.divider()
st.header("Environmental Factors/Predictors")

values = []

for feature in features:
    values.append(environmentalInput(feature, "main"))

st.info("Allowed inputs are restricted to range from the dataset to maximize accuracy as in this prototype predictions from different ecosystems may be innacurate")

if st.button("Click to Predict Bacterial Abundance"):
    sample = pd.DataFrame([values], columns=features)
    prediction = model.predict(sample)[0]

    results = pd.DataFrame({
        "Genus": genera,
        "Relative Abundance (%)": prediction * 100
    })

    results = results.sort_values("Relative Abundance (%)", ascending=False)
    st.dataframe(results)

    st.header("Predicted Bacterial Composition Graphs")

    fig = px.bar(
        results,
        x="Genus",
        y="Relative Abundance (%)",
        color="Genus",
        color_discrete_sequence=Colors
    )

    st.plotly_chart(fig)
    st.divider()

    ## Downloadable files
    st.download_button(
        "Download Predictions",
        results.to_csv(index=False),
        "bacterial_predictions.csv",
        mime="text/csv"
    )

st.divider()

## Explanation section
st.header("Importance of the Environmental Factors")
st.bar_chart(importance, color="#A7C957")
st.write("This graph shows the overall importance of each environtal variable in the prediction model from the inputted values")

st.divider()

# Model Performance Section
st.header("Model Performance Scores")

col1, col2, col3 = st.columns(3)

col1.metric("Random Test R²", "0.761")
col2.metric("Geographic MAE", "3.153 pp")
col3.metric("Dataset Samples", "317")

st.write("Model: Multi-output Random Forest")
st.write("Number of predicted genera:", len(genera))
st.write("Number of environmental predictors:", len(features))
st.warning("Like mentioned before, this model may perform significantly worse in unfamiliar locations")

st.divider()

## Comparison Feature
st.header("Environmental Scenario Comparison")

col1, col2 = st.columns(2)

scenarioA = []
scenarioB = []

with col1:
    st.subheader("Scenario A")

    for feature in features:
        scenarioA.append(environmentalInput(feature, "A"))

with col2:
    st.subheader("Scenario B")

    for feature in features:
        scenarioB.append(environmentalInput(feature, "B"))

if st.button("Compare Scenarios"):
    sampleA = pd.DataFrame([scenarioA], columns=features)
    sampleB = pd.DataFrame([scenarioB], columns=features)

    comparison = pd.DataFrame({
        "Genus": genera,
        "Scenario A": model.predict(sampleA)[0] * 100,
        "Scenario B": model.predict(sampleB)[0] * 100
    })

    st.dataframe(comparison)

    fig = px.bar(
        comparison,
        x="Genus",
        y=["Scenario A", "Scenario B"],
        barmode="group",
        color_discrete_sequence=["#A7C957", "#B08968"]
    )

    st.plotly_chart(fig)

st.divider()

# Public Dataset Credits
st.header("Aknowledgement of the Public Dataset Used")

st.write("""The environmental dataset was obtained through the Great Lakes
Atlas for Multi-omics Research (GLAMR)
The original dataset was collected by Crevecoeur et al. (2023)
and includes water samples from the Thames River,
Lake St. Clair, and Lake Erie sites.
Taxonomic data was obtained through the NCBI SRA Taxonomy Analysis Tool under Project code PRJNA877648.""")

st.write("Note: This also would mean that the accuracy of this prototype is most accurate when predicting conditions similar to those of Thames River, Lake Erie, and. Lake St. Clair.")

st.markdown("[GLAMR Database](https://glamr.earth.lsa.umich.edu/)")
st.markdown("[Original Research Publication](https://doi.org/10.3389/fmicb.2023.1073753)")
st.markdown("[NCBI BioProject](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA877648)")
