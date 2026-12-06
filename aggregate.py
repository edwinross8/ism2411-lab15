# Lab 15 - Module 15 - 
# - Edwin Ross - 
# - 11/30/26 -

import pandas as pd


# exercise 1

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.groupby("region")["revenue"].sum().reset_index())

print(df["order_date"].dt.month)

print(df.info())

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"] # calculate average order value (aov)

print(by_region.sort_values("aov", ascending=False))

by_region = df.groupby("region")["revenue"].sum().reset_index()
by_region = by_region.sort_values("revenue", ascending=False)

print(by_region)

import matplotlib.pyplot as plt

plt.figure(figsize=(10, 5))
plt.bar(by_region["region"], by_region["revenue"], color="#60a5fa")
plt.title("Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

# South had the highest total revenue at $605,454.95.


# exercise 2 - Monthly revenue trend

df["month"] = df["order_date"].dt.month

monthly_revenue = df.groupby("month")["revenue"].sum().reset_index()

plt.figure(figsize=(10, 5))
plt.plot(monthly_revenue["month"], monthly_revenue["revenue"], marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(range(1, 13))
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

print(monthly_revenue)

# Dec had the highest revenue at $199,684.11 and which was 25.82% above the average monthly revenue



# exercise 3 - Order size distribution

plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="#60a5fa", edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue")
plt.ylabel("Number of Orders")
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median order revenue:", df["revenue"].median())
print("Mean order revenue:", df["revenue"].mean())

# The distribution is right skewed because a small number of large orders upped the mean above the median

