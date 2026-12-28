# SQL Analysis 01
DESCRIBE project.retail_sales;

# Total Sales & Total Profit
SELECT
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    ROUND(SUM(Profit) / NULLIF(SUM(Sales), 0) * 100, 2)
        AS Profit_Margin_Percent,
    ROUND(SUM(Sales) / NULLIF(COUNT(DISTINCT Order_ID), 0), 2)
        AS Average_Order_Value
FROM project.retail_sales;

# Category-wise Sales & Profit
SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM project.retail_sales
GROUP BY Category
ORDER BY Total_Sales DESC;

 # OR
 
SELECT
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    COUNT(*) AS Total_Rows,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM project.retail_sales;

# Top 10 Products by Sales
SELECT
    Product_Name,
    SUM(Quantity) AS Total_Quantity,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM project.retail_sales
GROUP BY Product_Name
ORDER BY Total_Sales DESC
LIMIT 10;

#  City-wise Sales & Profit
SELECT
    City,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM project.retail_sales
GROUP BY City
ORDER BY Total_Sales DESC;

# Month-wise Sales & Profit
SELECT
    DATE_FORMAT(Order_Date, '%Y-%m') AS Sales_Month,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM project.retail_sales
GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
ORDER BY Sales_Month;

# Payment Mode Analysis
SELECT
    Payment_Mode,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Sales) AS Total_Sales
FROM project.retail_sales
GROUP BY Payment_Mode
ORDER BY Total_Orders DESC;

# Order Status Analysis
SELECT
    Order_Status,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales
FROM project.retail_sales
GROUP BY Order_Status
ORDER BY Total_Orders DESC;

# Discount vs Profit Analysis
SELECT
    Discount_Rate,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(AVG(Profit), 2) AS Average_Profit
FROM project.retail_sales
GROUP BY Discount_Rate
ORDER BY Discount_Rate;

# Loss-making Products
SELECT
    Product_Name,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM project.retail_sales
GROUP BY Product_Name
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC;

# Monthly Sales Growth
WITH Monthly_Sales AS (
    SELECT
        DATE_FORMAT(Order_Date, '%Y-%m') AS Sales_Month,
        SUM(Sales) AS Total_Sales
    FROM project.retail_sales
    GROUP BY DATE_FORMAT(Order_Date, '%Y-%m')
)
SELECT
    Sales_Month,
    ROUND(Total_Sales, 2) AS Total_Sales,
    ROUND(LAG(Total_Sales) OVER (
        ORDER BY Sales_Month
    ), 2) AS Previous_Sales,
    ROUND(
        (Total_Sales - LAG(Total_Sales) OVER (
            ORDER BY Sales_Month
        )) / NULLIF(LAG(Total_Sales) OVER (
            ORDER BY Sales_Month
        ), 0) * 100, 2
    ) AS Growth_Percent
FROM Monthly_Sales
ORDER BY Sales_Month;

# Year-wise Sales & Profit Growth
 WITH Yearly_Analysis AS (
    SELECT
        YEAR(Order_Date) AS Sales_Year,
        SUM(Sales) AS Total_Sales,
        SUM(Profit) AS Total_Profit
    FROM project.retail_sales
    GROUP BY YEAR(Order_Date)
)
SELECT
    Sales_Year,
    ROUND(Total_Sales, 2) AS Total_Sales,
    ROUND(Total_Profit, 2) AS Total_Profit,
    ROUND(
        (Total_Sales - LAG(Total_Sales) OVER (ORDER BY Sales_Year))
        / NULLIF(LAG(Total_Sales) OVER (ORDER BY Sales_Year), 0)
        * 100, 2
    ) AS Sales_Growth_Percent
FROM Yearly_Analysis
ORDER BY Sales_Year;