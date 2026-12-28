# =====================================
# RETAIL SALES & PROFIT ANALYSIS
# Data Analysis using Python
# Libraries: Pandas, Matplotlib
# Dataset: 15,000 Records
# =====================================

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv(r"C:\Users\Payal_Sharma\Desktop\Retail_Analysis\Data.csv")

print(df.head())
print(df.shape)
print(df.isnull().sum())
print("Duplicate Rows:", df.duplicated().sum())
df['Order_Date'] = pd.to_datetime(df['Order_Date'])

print(df['Order_Date'].dtype)
print(df.info())
print(df.describe())


#Retail Sales KPI Analysis

total_sales = df['Sales'].sum()
total_profit = df['Profit'].sum()
total_orders = df['Order_ID'].nunique()

profit_margin = (total_profit / total_sales) * 100

print("Retail Sales KPI Analysis")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Profit Margin:", round(profit_margin, 2), "%")


#Category-wise Sales & Profit Analysis

category_analysis = df.groupby('Category').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum')
)

print("Category-wise Sales & Profit Analysis")

#Top 10 Products Analysis

top_products = df.groupby('Product_Name').agg(
    Total_Quantity=('Quantity', 'sum'),
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum')
)

top_products = top_products.sort_values(
    by='Total_Sales', ascending=False
).head(10)

print(top_products)
print("Top 10 Products Analysis")
print(category_analysis)


#City-wise Sales & Profit Analysis

city_analysis = df.groupby('City').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum'),
    Total_Orders=('Order_ID', 'nunique')
)

city_analysis = city_analysis.sort_values(
    by='Total_Sales', ascending=False
)

print("City-wise Sales & Profit Analysis")
print(city_analysis)


#Monthly Sales Analysis

df['Month'] = df['Order_Date'].dt.to_period('M')

monthly_analysis = df.groupby('Month').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum')
)
print("Monthly Sales Analysis")
print(monthly_analysis)


#Payment Mode Analysis

payment_analysis = df.groupby('Payment_Mode').agg(
    Total_Orders=('Order_ID', 'nunique'),
    Total_Sales=('Sales', 'sum')
)

payment_analysis = payment_analysis.sort_values(
    by='Total_Orders', ascending=False
)
print("Payment Mode Analysis")
print(payment_analysis)


#Order Status Analysis

status_analysis = df.groupby('Order_Status').agg(
    Total_Orders=('Order_ID', 'nunique'),
    Total_Sales=('Sales', 'sum')
)

print("Order Status Analysis")
print(status_analysis)


#Discount vs Profit Analysis

discount_analysis = df.groupby('Discount_Rate').agg(
    Total_Sales=('Sales', 'sum'),
    Total_Profit=('Profit', 'sum'),
    Average_Profit=('Profit', 'mean')
)

print("Discount vs Profit Analysis")
print(discount_analysis.round(2))


#Category-wise Sales Chart

category_profit = df.groupby('Category')['Profit'].sum()

plt.figure(figsize=(10, 5))
category_profit.plot(kind='bar')

plt.title('Category-wise Profit Analysis')
plt.xlabel('Category')
plt.ylabel('Total Profit')
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('Category_Sales.png')
plt.show()


#Top 10 Products by Sales Chart

top_10_sales = df.groupby('Product_Name')['Sales'].sum()
top_10_sales = top_10_sales.sort_values(ascending=False).head(10)

plt.figure(figsize=(12, 6))
top_10_sales.plot(kind='bar')

plt.title('Top 10 Products by Sales')
plt.xlabel('Product Name')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('Top_10_Products.png')
plt.show()


#Monthly Sales Trend Chart

monthly_sales = df.groupby(
    df['Order_Date'].dt.to_period('M')
)['Sales'].sum()

plt.figure(figsize=(12, 6))
monthly_sales.plot(kind='line', marker='o')

plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig('Monthly_Sales_Trend.png')
plt.show()


#City-wise Sales Chart

city_sales = df.groupby('City')['Sales'].sum()
city_sales = city_sales.sort_values(ascending=False)

plt.figure(figsize=(12, 6))
city_sales.plot(kind='bar')

plt.title('City-wise Sales Analysis')
plt.xlabel('City')
plt.ylabel('Total Sales')
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('City_Wise_Sales.png')
plt.show()


#Payment Mode Analysis Chart

payment_orders = df.groupby('Payment_Mode')['Order_ID'].nunique()

plt.figure(figsize=(8, 8))
payment_orders.plot(
    kind='pie',
    autopct='%1.1f%%',
    startangle=90
)

plt.title('Orders by Payment Mode')
plt.ylabel('')
plt.tight_layout()

plt.savefig('Payment_Mode.png')
plt.show()


#Profit by City Chart

city_profit = df.groupby('City')['Profit'].sum()
city_profit = city_profit.sort_values(ascending=False)

plt.figure(figsize=(12, 6))
city_profit.plot(kind='bar')

plt.title('City-wise Profit Analysis')
plt.xlabel('City')
plt.ylabel('Total Profit')
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig('City_Wise_Profit.png')
plt.show()










