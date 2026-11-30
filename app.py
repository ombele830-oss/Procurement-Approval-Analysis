import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Procurement Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Procurement Approval Delay Analysis")

st.write(
    "Welcome to our Procurement Approval Delay Analysis System."
)

st.write(
    "This application helps identify delays in the procurement process."
)
st.sidebar.title("Navigation")

page = st.sidebar.selectbox(
    "Select Page",
    ["Dashboard", "Data Upload", "Delay Analysis"]
)

if page == "Dashboard":

    st.header("Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Requests", 20)
    col2.metric("Delayed Requests", 5)
    col3.metric("Pending Requests", 3)

    st.success("Dashboard is working successfully!")

elif page == "Data Upload":

    st.header("Upload Procurement Data")

    uploaded_file = st.file_uploader(
        "Upload your CSV file",
        type=["csv"]
    )

    if uploaded_file is not None:

        data = pd.read_csv(uploaded_file)

        st.subheader("Uploaded Data")

        st.dataframe(data)
elif page == "Delay Analysis":

    st.header("Procurement Delay Analysis")

    st.info("We will add delay calculations here.")
