import streamlit as st
st.title("Predicting Bacteria Genera Based Off of Environmental Factors") # chosen title
import pandas as pd
import numpy as np
import joblib
import plotly.express as px
modelData = joblib.load("microbial_model.pkl")
st.success("File has been loaded successfully.")

# st.write(type(modelData).__name__)
# if isinstance(modelData, dict):
#  st.write(list(modelData.keys()))

## Interactive Buttons Section
model = modelData["model"] # definitions
features = modelData["features"]
genera = modelData["genera"]
ranges = modelData["ranges"]
importance = modelData["importance"]

st.header("Environmental Factors/Predictors")
values = []
for feature in features:
    value = st.number_input(feature, min_value=float(ranges.loc["min", feature]), max_value=float(ranges.loc["max", feature]), value=float(ranges.loc["median", feature]))
    values.append(value)
st.info("Allowed inputs are restricted to range from the dataset to maximize accuracy as in this prototype predictions from different ecosystems may be innacurate")

if st.button("Click to Predict Bacterial Abundance"):
    sample = pd.DataFrame([values], columns=features)
    prediction = model.predict(sample)[0]
    results = pd.DataFrame({"Genus": genera, "Relative Abundance (%)": prediction * 100})
    results = results.sort_values("Relative Abundance (%)", ascending=False)
    st.dataframe(results)
    st.header("Predicted Bacterial Composition Graphs")
    fig = px.bar(results, x="Genus", y="Relative Abundance (%)", color="Genus")
    st.plotly_chart(fig)

## Downloadable files
    st.download_button("Download Predictions", results.to_csv(index=False), "bacterial_predictions.csv", mime="text/csv")
## Explanation section
st.header("Importance of the Environmental Factors")
st.bar_chart(importance)
st.write("This graph shows the overall importance of each environtal variable in the prediction model from the inputted values")
    

## OTHER
