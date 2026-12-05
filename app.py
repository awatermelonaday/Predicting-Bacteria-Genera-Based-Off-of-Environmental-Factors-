import streamlit as st
st.title("Predicting Bacteria Genera Based Off of Environmental Factors") # chosen title
import pandas as pd
import numpy as np
import joblib
modelData = joblib.load("microbial_model.pkl")
st.success("File has been loaded successfully.")

st.write(type(modelData).__name__)
if isinstance(modelData, dict):
  st.write(list(modelData.keys()))
