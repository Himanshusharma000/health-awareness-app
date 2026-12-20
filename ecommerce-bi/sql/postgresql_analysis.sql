-- PostgreSQL starter queries.
-- Import data/processed/retail_clean.csv into a table named retail_clean.
-- Ensure InvoiceDate is TIMESTAMP, Quantity and UnitPrice are numeric.
SELECT date_trunc('month', "InvoiceDate") AS month,
       SUM("Quantity" * "UnitPrice") AS revenue_gbp,
       COUNT(DISTINCT "InvoiceNo") AS orders,
       SUM("Quantity" * "UnitPrice") / NULLIF(COUNT(DISTINCT "InvoiceNo"),0) AS average_order_value
FROM retail_clean
GROUP BY 1 ORDER BY 1;

SELECT "Country", SUM("Quantity" * "UnitPrice") AS revenue_gbp,
       COUNT(DISTINCT "InvoiceNo") AS orders
FROM retail_clean
GROUP BY "Country" ORDER BY revenue_gbp DESC;

SELECT "CustomerID", MAX("InvoiceDate") AS last_purchase,
       COUNT(DISTINCT "InvoiceNo") AS order_frequency,
       SUM("Quantity" * "UnitPrice") AS monetary_value
FROM retail_clean
WHERE "CustomerID" IS NOT NULL
GROUP BY "CustomerID"
ORDER BY monetary_value DESC;
