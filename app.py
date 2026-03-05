import streamlit as st
import pandas as pd

st.set_page_config(page_title="Analytics System", layout="wide")

st.title(" Construction Site Analytics & Reporting System")
st.write("Upload site data collected from Google Forms and generate analytics automatically.")

st.header(" Upload Construction Site Data")
uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file:
    data = pd.read_csv(uploaded_file)

    st.success("File uploaded successfully!")

    st.subheader("Preview of Uploaded Data")
    st.dataframe(data.head())

else:
    st.info("Please upload a CSV file to start analytics.")
