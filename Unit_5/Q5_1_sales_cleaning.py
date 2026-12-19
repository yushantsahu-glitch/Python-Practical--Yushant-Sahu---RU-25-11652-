# Name: <Yushant Sahu> | Roll No: <ERP = RU-25-11652> | Unit: 5 | Question: 5.1
import os
import numpy as np, pandas as pd
os.chdir(os.path.dirname(os.path.abspath(__file__)))

df = pd.DataFrame({"Order_ID": range(1, 16), "Date": pd.date_range("2026-01-01", periods=15, freq="3D"),
    "Region": ["N", "S", "E", "W", "N", np.nan, "E", "W", "S", "N", "E", "S", "W", "N", "E"],
    "Category": ["Elec", "Cloth", "Furn", "Elec", "Cloth", "Furn", "Elec", "Cloth", np.nan, "Elec", "Furn", "Cloth", "Elec", "Furn", "Cloth"],
    "Product": list("ABCDEFGHIJKLMNO"),
    "Units_Sold": [5, 12, np.nan, 8, 25, 4, 7, np.nan, 18, 6, 3, 14, 5, 9, 40],
    "Unit_Price": [5500, 250, 450, 3000, 60, np.nan, 2000, 180, 90, 1200, 2500, 150, 3500, 800, 15]})
df = pd.concat([df, df.iloc[[2, 6]]], ignore_index=True)           # 2 duplicates
print("Missing:\n", df.isna().sum(), "\nDuplicates:", df.duplicated().sum())

df = df.drop_duplicates().reset_index(drop=True)
for c in ("Units_Sold", "Unit_Price"): df[c] = df[c].fillna(df[c].median())
for c in ("Region", "Category"): df[c] = df[c].fillna(df[c].mode()[0])
df["Total_Sales"] = (df.set_index("Order_ID")["Units_Sold"] * df.set_index("Order_ID")["Unit_Price"]).values  # aligned Series math
print(df.head())
print("loc :\n", df.loc[df["Total_Sales"] > 10000, ["Order_ID", "Region", "Total_Sales"]])
print("iloc:\n", df.iloc[:3, :4])
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print(df.describe())
