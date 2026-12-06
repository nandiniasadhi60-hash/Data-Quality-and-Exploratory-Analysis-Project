
import polars as pl

def load_dataset():
    df = pl.read_csv("data/raw/dataset.csv")

    print("Dataset loaded successfully!")
    print(df)

    return df


if __name__ == "__main__":
    load_dataset()
