# 1. All four charts show their main findings clearly through their titles
# and labels. I would keep the chart types but add more explanation to the
# histogram so the negative values are clearer.
# 2. Q1: The South region generated $605,454.95, which was 27.83% above the
# average regional revenue. Q2: December generated $199,684.11, which was 26.48% 
# above the average monthly revenue. Q3: The mean was $409.32 and the median was
# $144.99, showing that the distribution is right-skewed. 
# 3. The hardest part was grouping the data and calculating averages. I also 
# needed practice formatting dates and creating charts.  

import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns 

df = pd.read_csv('data/clean_sales.csv', parse_dates=["order_date"])

print(df.head()) # top 5 rows

print(df.groupby("region")["revenue"].sum().reset_index()) # groupby region and sum revenue

df["month"] = df["order_date"].dt.month 

print(df["month"])

# count counts non-blank values 

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()
by_region["aov"]= by_region["revenue"] / by_region["order_id"] # average order value

print(by_region.sort_values("aov", ascending=False))

# ==========================================
# EXERCISE 1: Revenue by Region
# ==========================================
# Business question: Which region generates the most revenue? 

by_region = (df.groupby("region")["revenue"].sum().reset_index()
             .sort_values("revenue", ascending=False))

print(by_region)
plt.figure(figsize=(10,5))
plt.bar(by_region["region"], by_region["revenue"], color="#B593CF")
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# The South region generated the highest revenue at $605,454.95. 

# ==========================================
# EXERCISE 2: Monthly Revenue Trend
# ==========================================
# Business question: Which month has the highest revenue?

df["month"] = df["order_date"].dt.month 

monthly = (
    df.groupby("month")["revenue"]
    .sum()
    .reindex(range(1,13), fill_value=0) 
)

print(monthly)

plt.figure(figsize=(10, 5))
plt.plot(monthly.index, monthly.values, marker = "o", color="#93CACF")
plt.xticks(range(1,13), [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
])
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.close()

average = monthly.mean()
peak_month = monthly.idxmax()
peak_revenue = monthly.max()
percentage = ((peak_revenue - average) / average) * 100

print("Peak month:", peak_month)
print("Peak revenue:", peak_revenue)
print("Percentage above average:", percentage)

# December had the highest revenue at $199,684.11, which was 26.48% above the average monthly revenue.

# ==========================================
# EXERCISE 3: Order Size Distribution
# ==========================================
# Business question: How is order revenue distributed?

plt.figure(figsize=(10, 5))
plt.hist(df["revenue"], bins=20, color="#E0E496")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.close()

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())
print("Skewness:", df["revenue"].skew())

# The distribution is strongly right-skewed because the mean ($409.32) is much higher than the median ($144.99). This means a few unusually large orders are pulling the average upward.

# ==========================================
# EXERCISE 4: Average Order Value by Category
# ==========================================
# Business question: Which product category has the highest average order value? 
# A bar chart makes it easy to compare average order values across categories 

category_aov = df.groupby("product_category").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

category_aov["average_order_value"] = (
    category_aov["total_revenue"]/category_aov["order_count"]
)

category_aov = category_aov.sort_values(
    "average_order_value", ascending=False
)

print(category_aov)

plt.figure(figsize=(10,5))
plt.bar(category_aov["product_category"], category_aov["average_order_value"], color="#EDBB97")
plt.title("Average Order Value by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.close()

# ==========================================
# EXERCISE 5: Seaborn Version
# ==========================================
# Business question: How does revenue compare across regions?
# Seaborn version of Q1.
# Seaborn makes the chart with less formatting code. 

plt.figure(figsize=(10, 5))
sns.barplot(data=by_region, x="region", y="revenue", color="#E496BA")
plt.title("Total Revenue by Region - Seaborn")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.close()

# One difference is that Seaborn creates the bar chart with less code.

# ==========================================
# EXERCISE 6: Multiple Aggregations
# ==========================================
# Business question: Which region has the most orders and highest average order value?

by_region = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("order_id", "count")
).reset_index()

by_region["average_order_value"] = (
    by_region["total_revenue"]/by_region["order_count"]
)

print(by_region)

print("Region with most orders:")
print(by_region.loc[by_region["order_count"].idxmax()])

print("Region with highest average order value:")
print(by_region.loc[by_region["average_order_value"].idxmax()])

# The South region had the most orders with 1,465.
# The North region had the highest average order value at $454.00.





