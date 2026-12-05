import streamlit as st
st.set_page_config(page_title="Predicting Bacteria Genera Based Off of Environmental Factors",page_icon="🦠🧬",layout="wide")
st.caption("Machine Learning Prototype Project Created Using Samples from a Public Dataset From Thames River,Lake Erie, and Lake Saint Clair in an Effort to Make Bacterial Analysis Easier")
st.title("Predicting Bacteria Genera Based Off of Environmental Factors") # chosen title

import pandas as pd
import numpy as np
import joblib
import plotly.express as px

modelData = joblib.load("microbial_model.pkl")
st.success("File has been loaded successfully.")

## Interactive Buttons Section
model = modelData["model"] # definitions
features = modelData["features"]
genera = modelData["genera"]
ranges = modelData["ranges"]
importance = modelData["importance"]

st.divider()
st.header("Environmental Factors/Predictors")

values = []

for feature in features:
    value = st.slider(
        feature,
        min_value=float(ranges.loc["min", feature]),
        max_value=float(ranges.loc["max", feature]),
        value=float(ranges.loc["median", feature])
    )
    values.append(value)

st.info("Allowed inputs are restricted to range from the dataset to maximize accuracy as in this prototype predictions from different ecosystems may be innacurate")

if st.button("Click to Predict Bacterial Abundance"):
    sample = pd.DataFrame([values], columns=features)
    prediction = model.predict(sample)[0]
    results = pd.DataFrame({"Genus": genera, "Relative Abundance (%)": prediction * 100})
    results = results.sort_values("Relative Abundance (%)", ascending=False)
    st.dataframe(results)

    st.header("Predicted Bacterial Composition Graphs")

    fig = px.bar(
        results,
        x="Genus",
        y="Relative Abundance (%)",
        color="Genus",
        color_discrete_sequence=px.colors.qualitative.Safe
    )

    st.plotly_chart(fig)
    st.divider()

    ## Downloadable files
    st.download_button("Download Predictions", results.to_csv(index=False), "bacterial_predictions.csv", mime="text/csv")

st.divider()
## Explanation section
st.header("Importance of the Environmental Factors")
st.bar_chart(importance, color="#0D9488")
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
col1.subheader("Scenario A")
col2.subheader("Scenario B")
scenarioA = []
scenarioB = []
for feature in features:
    minimum = float(ranges.loc["min", feature])
    maximum = float(ranges.loc["max", feature])
    median = float(ranges.loc["median", feature])
    scenarioA.append(col1.slider(
        feature, minimum, maximum, median,
        key=f"A_{feature}"))
    scenarioB.append(col2.slider(
        feature, minimum, maximum, median,
        key=f"B_{feature}"))
if st.button("Compare Scenarios"):
    sampleA = pd.DataFrame([scenarioA], columns=features)
    sampleB = pd.DataFrame([scenarioB], columns=features)
    comparison = pd.DataFrame({
        "Genus": genera,
        "Scenario A": model.predict(sampleA)[0] * 100,
        "Scenario B": model.predict(sampleB)[0] * 100})
    st.dataframe(comparison)
    fig = px.bar(
        comparison,
        x="Genus",
        y=["Scenario A", "Scenario B"],
        barmode="group",
        color_discrete_sequence=["#0D9488", "#2563EB"]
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
