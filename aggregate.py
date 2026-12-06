# Lab 15 - Module 15 - 
# - Edwin Ross - 
# - 11/30/26 -

import pandas as pd
import seaborn as sns


# exercise 1

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])

print(df.groupby("region")["revenue"].sum().reset_index())

print(df["order_date"].dt.month)

print(df.info())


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

# Business question: Which region generates the most revenue?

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

# December had the highest revenue at $199,684.11, which was 25.82% above the average monthly revenue.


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

# exercise 4 - Custom business question

# Business question: Which product categories generate the most revenue?

# a bar chart makes it easy to compare the total revenue across categories 

by_category = df.groupby("product_category")["revenue"].sum().reset_index()
by_category = by_category.sort_values("revenue", ascending=False)

plt.figure(figsize=(10, 5))
plt.bar(by_category["product_category"], by_category["revenue"], color="#60a5fa")
plt.title("Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Total Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

print(by_category)

# Electronics generated the highest revenue at $622,376.87.


# exercise 5 - Seaborn equivalent of Q1

plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="#60a5fa")
plt.title("Revenue by Region (Seaborn)")
plt.xlabel("Region")
plt.ylabel("Revenue")
plt.savefig("charts/q5_seaborn.png")
plt.show()

# Seaborn creates the bar chart with less code than Matplotlib.

# Exercise 6 - Multiple aggregations by region

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

by_region["aov"] = by_region["revenue"] / by_region["order_id"] # calculate average order value (aov)

print(by_region.sort_values("aov", ascending=False))

# South had the most orders (1,465), while North had the highest average order value ($454.00).

