# AKANKSHA PRASAD
# RU-25-10124
# UNIT-5

import pandas as pd
import numpy as np

# Create sales dataset
data = [
    [101, "2026-01-01", "North", "Electronics", "Mouse", 5, 500],
    [102, "2026-01-02", "South", "Furniture", "Chair", 3, 1500],
    [103, "2026-01-03", "East", "Electronics", "Keyboard", np.nan, 800],
    [104, "2026-01-04", "West", "Grocery", "Rice", 10, 60],
    [105, "2026-01-05", "North", "Furniture", "Table", 2, 4000],
    [106, "2026-01-06", None, "Grocery", "Oil", 6, 150],
    [107, "2026-01-07", "South", "Electronics", "Monitor", 2, 7000],
    [108, "2026-01-08", "East", "Furniture", "Desk", 1, 5000],
    [109, "2026-01-09", "West", "Grocery", "Wheat", 8, 50],
    [110, "2026-01-10", "North", None, "USB", 4, 300],
    [111, "2026-01-11", "South", "Furniture", "Sofa", 1, 12000],
    [112, "2026-01-12", "East", "Grocery", "Sugar", 7, 45],
    [113, "2026-01-13", "West", "Electronics", "Headphones", 3, np.nan],
    [114, "2026-01-14", "North", "Grocery", "Tea", 5, 250],
    [115, "2026-01-15", "South", "Electronics", "Webcam", 2, 1800]
]

columns = [
    "Order_ID", "Date", "Region", "Category",
    "Product", "Units_Sold", "Unit_Price"
]

df = pd.DataFrame(data, columns=columns)

# Add duplicate rows
df = pd.concat([df, df.iloc[[1, 4]]], ignore_index=True)

print("Original Data:")
print(df)

# Convert Date
df["Date"] = pd.to_datetime(df["Date"])

# Remove duplicate rows
df = df.drop_duplicates()

# Fill missing values
df["Region"] = df["Region"].fillna(
    df["Region"].mode()[0]
)

df["Category"] = df["Category"].fillna(
    df["Category"].mode()[0]
)

df["Units_Sold"] = df["Units_Sold"].fillna(
    df["Units_Sold"].median()
)

df["Unit_Price"] = df["Unit_Price"].fillna(
    df["Unit_Price"].median()
)

# Calculate Total Sales using Series arithmetic
df["Total_Sales"] = (
    df["Units_Sold"] * df["Unit_Price"]
)

print("\nCleaned Data:")
print(df)

# Demonstrate loc and iloc
print("\nUsing loc:")
print(df.loc[0:2, ["Product", "Total_Sales"]])

print("\nUsing iloc:")
print(df.iloc[0:3, 0:4])

# Grouped summary
print("\nGrouped Summary:")
summary = df.groupby(
    ["Region", "Category"]
)["Total_Sales"].agg(
    ["sum", "mean", "count"]
)

print(summary)

# Statistical description
print("\nSales Description:")
print(df["Total_Sales"].describe())


#output
#Original Data:
 #   Order_ID        Date Region     Category     Product  Units_Sold  Unit_Price
# 0        101  2026-01-01  North  Electronics       Mouse         5.0       500.0
# 1        102  2026-01-02  South    Furniture       Chair         3.0      1500.0
# 2        103  2026-01-03   East  Electronics    Keyboard         NaN       800.0
# 3        104  2026-01-04   West      Grocery        Rice        10.0        60.0
# 4        105  2026-01-05  North    Furniture       Table         2.0      4000.0
# 5        106  2026-01-06    NaN      Grocery         Oil         6.0       150.0
# 6        107  2026-01-07  South  Electronics     Monitor         2.0      7000.0
# 7        108  2026-01-08   East    Furniture        Desk         1.0      5000.0
# 8        109  2026-01-09   West      Grocery       Wheat         8.0        50.0
# 9        110  2026-01-10  North          NaN         USB         4.0       300.0
# 10       111  2026-01-11  South    Furniture        Sofa         1.0     12000.0
# 11       112  2026-01-12   East      Grocery       Sugar         7.0        45.0
# 12       113  2026-01-13   West  Electronics  Headphones         3.0         NaN
# 13       114  2026-01-14  North      Grocery         Tea         5.0       250.0
# 14       115  2026-01-15  South  Electronics      Webcam         2.0      1800.0
# 15       102  2026-01-02  South    Furniture       Chair         3.0      1500.0
# 16       105  2026-01-05  North    Furniture       Table         2.0      4000.0

# Cleaned Data:
#   Order_ID       Date Region     Category     Product  Units_Sold  Unit_Price  Total_Sales
# 0        101 2026-01-01  North  Electronics       Mouse        5.0       500.0       2500.0
# 1        102 2026-01-02  South    Furniture       Chair         3.0      1500.0       4500.0
# 2        103 2026-01-03   East  Electronics    Keyboard         3.5       800.0       2800.0
# 3        104 2026-01-04   West      Grocery        Rice        10.0        60.0        600.0
# 4        105 2026-01-05  North    Furniture       Table         2.0      4000.0       8000.0
# 5        106 2026-01-06   West      Grocery         Oil         6.0       150.0        900.0
# 6        107 2026-01-07  South  Electronics     Monitor         2.0      7000.0      14000.0
# 7        108 2026-01-08   East    Furniture        Desk         1.0      5000.0       5000.0
# 8        109 2026-01-09   West      Grocery       Wheat         8.0        50.0        400.0
# 9        # 110 2026-01-10  North  Electronics         USB         4.0       300.0       1200.0
# 10       # 111 2026-01-11  South    Furniture        Sofa         1.0     12000.0      12000.0
# 11       # 112 2026-01-12   East      Grocery       Sugar         7.0        45.0        315.0
# 12       # 113 2026-01-13   West  Electronics  Headphones         3.0       650.0       1950.0
# 13       # 114 2026-01-14  North      Grocery         Tea         5.0       250.0       1250.0
# 14       # 115 2026-01-15  South  Electronics      Webcam         2.0      1800.0       3600.0
#Using loc:
#  Product  Total_Sales
# 0     Mouse       2500.0
# 1     Chair       4500.0
# 2  Keyboard       2800.0

# Using iloc:
 #  Order_ID       Date Region     Category
# 0       101 2026-01-01  North  Electronics
# 1       102 2026-01-02  South    Furniture
# 2       103 2026-01-03   East  Electronics

# Grouped Summary:
#                       sum    mean  count
# Region Category                           
# East   Electronics   2800.0  2800.0      1
 #      Furniture     5000.0  5000.0      1
  #     Grocery        315.0   315.0      1
#North  Electronics   3700.0  1850.0      2
#       Furniture     8000.0  8000.0      1
 #      Grocery       2150.0  1075.0      2
#South  Electronics  17600.0  8800.0      2
 #      Furniture    16500.0  8250.0      2
#West   Electronics   1950.0  1950.0      1
 #      Grocery       1000.0   500.0      2

# Sales Description:
# count       15.000000
# mean      3934.333333
# std       4245.582102
# min        315.000000
# 25%       1050.000000
# 50%       2500.000000
# 75%       4750.000000
# max      14000.000000
# Name: Total_Sales, dtype: float64