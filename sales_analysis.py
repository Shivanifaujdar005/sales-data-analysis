import pandas as pd

#load data
df=pd.read_csv('sales_cleaned.csv')

# 1.sales by region
sales_region=df.groupby("Region")["Sales"].sum()
print("Sales by Region:\n",sales_region)

#2. profit by category
profit_cat=df.groupby("Category")["Profit"].sum()
print("\nProfit by category:\n", profit_cat)

#3.top five sub-categories by sales
subcat_top5=(
    df.groupby("Sub-Category")["Sales"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)
print("\nTop 5 Sub-Categories:\n",subcat_top5)

#4. sales by ship mode
shipmode_sales = df.groupby("Ship Mode")["Sales"].sum()
print("\nSales by Ship Mode:\n", shipmode_sales)