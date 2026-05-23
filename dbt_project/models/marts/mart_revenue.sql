SELECT
    t.product_category_name_english AS category,
    DATE_TRUNC('month', o.order_purchase_date) AS month,
    COUNT(DISTINCT o.order_id) AS total_orders,
    ROUND(SUM(i.price), 2) AS total_revenue,
    ROUND(SUM(i.freight_value), 2) AS total_freight,
    ROUND(SUM(i.total_item_value), 2) AS total_gmv
FROM {{ ref('stg_orders') }} o
JOIN {{ ref('stg_items') }} i ON o.order_id = i.order_id
JOIN {{ ref('stg_products') }} p ON i.product_id = p.product_id
JOIN {{ source('main', 'product_category_translation') }} t 
    ON p.product_category_name = t.product_category_name
WHERE o.order_status = 'delivered'
GROUP BY 1, 2