
import polars as pl


def check_data_quality(df):

    print("\n===== DATA QUALITY REPORT =====")

    # Dataset shape
    print("\nDataset Shape:")
    print(f"Rows: {df.height}")
    print(f"Columns: {df.width}")

    # Column data types
    print("\nColumn Data Types:")
    print(df.schema)

    # Missing values
    print("\nMissing Values:")
    missing_values = df.null_count()
    print(missing_values)

    # Duplicate rows
    duplicate_count = df.height - df.unique().height

    print("\nDuplicate Rows:")
    print(duplicate_count)

    print("\n===== QUALITY CHECK COMPLETED =====")


if __name__ == "__main__":

    df = pl.read_csv("data/raw/dataset.csv")

    check_data_quality(df)
