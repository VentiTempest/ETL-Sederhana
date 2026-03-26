import pandas as pd
def save_to_csv(df: pd.DataFrame, filename="goods.csv") -> None:
    """Menyimpan DataFrame ke file CSV lokal."""
    df.to_csv(filename, index=False)
    print(f"Saved! {filename}")