
# Data Quality and Exploratory Analysis

## Project Description
This project performs data quality checking, data cleaning, and exploratory data analysis using Python and Polars. It identifies missing values, duplicate records, and analyzes dataset statistics through a Streamlit dashboard.

## Features
- Load CSV datasets
- Detect missing values
- Identify duplicate records
- Clean and process data
- Generate summary statistics
- Analyze department-wise data
- Visualize data using charts
- Download cleaned dataset

## Technologies Used
- Python
- Polars
- Streamlit
- Matplotlib
- Seaborn

## Project Structure
```text
Data_Quality_Exploratory_Analysis/
├── app.py
├── requirements.txt
├── data/
│   ├── raw/
│   └── processed/
├── src/
│   ├── data_loader.py
│   ├── data_quality.py
│   ├── data_cleaning.py
│   └── exploratory_analysis.py
├── outputs/
└── reports/
```

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Project

First, clean the dataset:

```bash
python -m src.data_cleaning
```

Run exploratory analysis:

```bash
python -m src.exploratory_analysis
```

Start the dashboard:

```bash
python -m streamlit run app.py
```

## Dataset
The project uses a CSV dataset containing employee information such as Name, Age, City, Salary, and Department.

## Author
Data Analytics Project
