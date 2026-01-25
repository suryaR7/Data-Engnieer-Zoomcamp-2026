import argparse
import pandas as pd

parser = argparse.ArgumentParser(description="Pipeline job")

parser.add_argument("--month", type=int, required=True)
parser.add_argument("--year", type=int, required=True)

args = parser.parse_args()

month = args.month
year = args.year

print("Parsed args:", args)

df = pd.DataFrame({
    "day": [1, 2],
    "num_passengers": [3, 4]
})

df["month"] = month
df["year"] = year

print(df.head())

df.to_parquet(f"output_{year}_{month}.parquet")

print(f"hello pipeline, month={month}, year={year}")
