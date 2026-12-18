
-- 1. Total records
SELECT COUNT(*) AS Total_Records
FROM sales_enriched;

-- 2. Check duplicate OrderID
SELECT OrderID, COUNT(*) AS Duplicate_Count
FROM sales_enriched
GROUP BY OrderID
HAVING COUNT(*) > 1;

-- 3. Product-wise delivered revenue
SELECT ProductName,
       SUM(NetRevenue) AS Total_Revenue
FROM sales_enriched
WHERE Status = 'Delivered'
GROUP BY ProductName
ORDER BY Total_Revenue DESC;

-- 4. Branch-wise order count
SELECT Branch, COUNT(*) AS Total_Orders
FROM sales_enriched
GROUP BY Branch;

-- 5. Payment mode distribution
SELECT PaymentMode, COUNT(*) AS Total_Orders
FROM sales_enriched
GROUP BY PaymentMode;

-- 6. Cancelled and returned orders
SELECT Status, COUNT(*) AS Total_Orders
FROM sales_enriched
WHERE Status IN ('Cancelled', 'Returned')
GROUP BY Status;

-- 7. Verify profit
SELECT SUM(Profit) AS Total_Profit
FROM sales_enriched
WHERE Status = 'Delivered';
