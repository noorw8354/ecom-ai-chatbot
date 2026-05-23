SELECT
    order_status,
    DATE_TRUNC('month', order_purchase_date) AS month,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(AVG(DATEDIFF('day', order_purchase_date, order_delivered_date)), 1) AS avg_delivery_days
FROM {{ ref('stg_orders') }}
GROUP BY 1, 2