import pandas as pd

df = pd.read_csv("data/PubMed_200k_RCT/train.csv")

print("=" * 50)
print(df.head())

print("\n")
print("=" * 50)
print(df.info())

print("\n")
print("=" * 50)
print(df.columns)

print("\n")
print("=" * 50)
print(df.iloc[0])