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

print("---Exercise 1---")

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

print("---Exercise 2---")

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