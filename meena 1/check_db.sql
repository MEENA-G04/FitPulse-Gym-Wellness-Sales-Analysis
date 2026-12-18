-- 1. Check available tables
SELECT name
FROM sqlite_master
WHERE type = 'table';

-- 2. Check total records
SELECT COUNT(*) AS Total_Records
FROM sales_enriched;

-- 3. View records
SELECT OrderID, ProductName, Status
FROM sales_enriched;