import streamlit as st
import pandas as pd
import numpy as np
import pickle
with open("salary_linear_model.pickle","rb") as f:
    salary_linear_model=pickle.load(f)
st.title("Linear Regression Model")
st.write("Please enter the employee's experience in years and press the Button **Salary Prediction**")
st.set_page_config(page_title="Salary Prediction App",layout="centered")
Experience=st.number_input("Please Enter Experience in Years")
if st.button("Salary Prediction"):
    Prediction=salary_linear_model.predict([[Experience]])
    st.success(f"PREDICTED   SALARY:     {Prediction[0]}")



