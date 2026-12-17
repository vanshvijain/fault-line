SELECT
    c.name,
    c.city,
    SUM(o.quantity * p.price) AS revenue
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN products p ON o.product_id = p.product_id
GROUP BY c.name, c.city
ORDER BY revenue DESC