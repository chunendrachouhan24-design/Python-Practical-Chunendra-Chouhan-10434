# Name: Chunendra Chouhan | Roll No: RU-25-10434 | Unit: 5 | Question: 5.1
import pandas as pd
import numpy as np

data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-03", "South", "Clothing", "Shirt", 3, 700],
    [1003, "2026-01-04", "East", "Electronics", "Keyboard", 1, 1200],
    [1004, "2026-01-05", "West", "Home", "Lamp", 2, 900],
    [1005, "2026-01-06", "North", "Clothing", "Jeans", 2, 1500],
    [1006, "2026-01-07", "South", "Home", "Chair", 1, 2500],
    [1007, "2026-01-08", "East", "Electronics", "Monitor", 1, 8000],
    [1008, "2026-01-09", "West", "Clothing", "Jacket", 2, 2200],
    [1009, "2026-01-10", "North", "Home", "Bottle", np.nan, 300],
    [1010, "2026-01-11", "South", "Electronics", "Webcam", 2, np.nan],
    [1011, "2026-01-12", "East", "Clothing", "Shoes", 1, 1800],
    [1012, "2026-01-13", "West", "Home", "Desk", 1, 4000],
    [1013, "2026-01-14", "North", "Electronics", "Speaker", 2, 1600],
    [1014, "2026-01-15", "South", "Clothing", "Cap", 4, 250],
    [1015, "2026-01-16", "East", "Home", "Clock", 2, 650]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # Add 2 duplicate rows.

print("Original data:\\n", df)
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
df["Date"] = pd.to_datetime(df["Date"])

# Series arithmetic and index alignment.
units = df["Units_Sold"]
prices = df["Unit_Price"]
df["Total_Sales"] = units.mul(prices).reindex(df.index)

print("\\nCleaned data:\\n", df)
print("\\nRows using loc (first five):\\n", df.loc[df.index[:5], ["Order_ID", "Region", "Total_Sales"]])
print("\\nRows using iloc (first three):\\n", df.iloc[:3])
print("\\nSummary by Region:\\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\\nSummary by Category:\\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\\nDescribe:\\n", df.describe(include="all"))
df.to_csv("cleaned_sales.csv", index=False)
print("\\nSaved cleaned_sales.csv")
