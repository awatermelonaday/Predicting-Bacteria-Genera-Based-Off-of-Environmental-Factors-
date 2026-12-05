import streamlit as st
st.title("Predicting Bacteria Genera Based Off of Environmental Factors")
import pandas as pd
import numpy as np
import joblib
modelData = joblib.load("microbial_model.pkl")
st.success("File has been loaded successfully.")
