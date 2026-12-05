import streamlit as st
st.title("Predicting Bacteria Genera Based Off of Environmental Factors") # chosen title
import pandas as pd
import numpy as np
import joblib
modelData = joblib.load("microbial_model.pkl")
st.success("File has been loaded successfully.")

# st.write(type(modelData).__name__)
# if isinstance(modelData, dict):
#  st.write(list(modelData.keys()))

model = modelData["model"] # definitions
features = modelData["features"]
genera = modelData["genera"]
ranges = modelData["ranges"]
st.header("Environmental Factors/Predictors")
values = []
for feature in features:
    value = st.number_input(feature, value=float(ranges.loc["median", feature]))
    values.append(value)

if st.button("Click to Predict Bacterial Abundance"):
    sample = pd.DataFrame([values], columns=features)
    prediction = pd.DataFrame([values], columns=features)
    results = pd.DataFrame({"Genus":genera, "Relative Abundance (%)": prediction * 100})
    results = results.sort_values("Relative Abundance (%)", ascending=False)
    st.dataframe(results)
