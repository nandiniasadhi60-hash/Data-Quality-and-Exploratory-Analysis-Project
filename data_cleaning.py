
import polars as pl


def clean_dataset():

    # Load original dataset
    df = pl.read_csv("data/raw/dataset.csv")

    print("Original Dataset:")
    print(df)

    # Remove duplicate rows
    df = df.unique()

    # Fill missing Age with average Age
    age_mean = df.select(pl.col("Age").mean()).item()

    df = df.with_columns(
        pl.col("Age").fill_null(age_mean)
    )

    # Fill missing Salary with average Salary
    salary_mean = df.select(pl.col("Salary").mean()).item()

    df = df.with_columns(
        pl.col("Salary").fill_null(salary_mean)
    )

    # Save cleaned dataset
    df.write_csv("data/processed/cleaned_dataset.csv")

    print("\nCleaned Dataset:")
    print(df)

    print("\nCleaned dataset saved successfully!")


if __name__ == "__main__":
    clean_dataset()
