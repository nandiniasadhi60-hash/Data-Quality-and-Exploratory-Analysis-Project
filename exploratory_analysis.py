
import polars as pl
from pathlib import Path


def perform_analysis():

    # Load cleaned dataset
    file_path = "data/processed/cleaned_dataset.csv"
    df = pl.read_csv(file_path)

    print("\n===== EXPLORATORY DATA ANALYSIS =====")

    # Dataset information
    print("\nDataset Shape:")
    print(f"Rows: {df.height}")
    print(f"Columns: {df.width}")

    # Summary statistics
    print("\nSummary Statistics:")
    summary = df.select(
        pl.col("Age").mean().alias("Average Age"),
        pl.col("Salary").mean().alias("Average Salary"),
        pl.col("Salary").min().alias("Minimum Salary"),
        pl.col("Salary").max().alias("Maximum Salary")
    )

    print(summary)

    # Department employee count
    print("\nEmployees by Department:")
    department_count = df.group_by("Department").agg(
        pl.len().alias("Employee Count")
    )

    print(department_count)

    # Create output folder if it does not exist
    Path("outputs").mkdir(parents=True, exist_ok=True)

    # Save summary statistics
    summary.write_csv("outputs/summary_statistics.csv")

    # Save department analysis
    department_count.write_csv("outputs/department_analysis.csv")

    # Save missing value report
    missing_values = df.null_count()
    missing_values.write_csv("outputs/missing_values.csv")

    print("\nAnalysis completed successfully!")
    print("Results saved in the outputs folder.")


if __name__ == "__main__":
    perform_analysis()
