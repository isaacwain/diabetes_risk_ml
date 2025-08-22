import pandas as pd
from pathlib import Path

RAW = Path(__file__).parent.parent/"data"/"raw"/"diabetes.csv"

def main():
    assert RAW.exists(), f"Missing file: {RAW}"
    df = pd.read_csv(RAW)
    print("Shape:", df.shape)   # expected: 768, 9
    print("Columns:", list(df.columns))
    if "Outcome" in df.columns:
        print("Target counts:\n", df["Outcome"].value_counts())
    else:
        print("Expected a column named 'Outcome'")
    print("\nHead:")
    print(df.head(5))

if __name__ == "__main__":
    main()