
import streamlit as st
import polars as pl
import matplotlib.pyplot as plt
from pathlib import Path

st.set_page_config(
    page_title="Data Quality Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Data Quality and Exploratory Analysis")
st.write("Analyze, clean, and explore your dataset.")

# Load cleaned dataset
file_path = "data/processed/cleaned_dataset.csv"

if not Path(file_path).exists():
    st.error("Cleaned dataset not found. Please run data_cleaning.py first.")
    st.stop()

df = pl.read_csv(file_path)

# Dataset overview
st.subheader("Dataset Overview")

col1, col2, col3 = st.columns(3)

col1.metric("Total Rows", df.height)
col2.metric("Total Columns", df.width)
col3.metric("Duplicate Rows", df.height - df.unique().height)

# Display dataset
st.subheader("Cleaned Dataset")
st.dataframe(df.to_pandas(), use_container_width=True)

# Summary statistics
st.subheader("Summary Statistics")

summary = df.select(
    pl.col("Age").mean().alias("Average Age"),
    pl.col("Salary").mean().alias("Average Salary"),
    pl.col("Salary").min().alias("Minimum Salary"),
    pl.col("Salary").max().alias("Maximum Salary")
)

st.dataframe(summary.to_pandas(), use_container_width=True)

# Department chart
st.subheader("Employees by Department")

department_count = df.group_by("Department").agg(
    pl.len().alias("Employee Count")
)

fig, ax = plt.subplots()

ax.bar(
    department_count["Department"].to_list(),
    department_count["Employee Count"].to_list()
)

ax.set_xlabel("Department")
ax.set_ylabel("Employee Count")
ax.set_title("Department-wise Employee Distribution")

st.pyplot(fig)

# Download cleaned dataset
st.subheader("Download Cleaned Dataset")

csv_data = df.write_csv()

st.download_button(
    label="Download CSV",
    data=csv_data,
    file_name="cleaned_dataset.csv",
    mime="text/csv"
)

st.success("Dashboard loaded successfully!")
