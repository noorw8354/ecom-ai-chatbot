SELECT
    s.seller_id,
    s.seller_city,
    s.seller_state,
    COUNT(DISTINCT i.order_id) AS total_orders,
    ROUND(SUM(i.price), 2) AS total_revenue,
    ROUND(AVG(r.review_score), 2) AS avg_review_score
FROM {{ ref('stg_sellers') }} s
JOIN {{ ref('stg_items') }} i ON s.seller_id = i.seller_id
JOIN {{ ref('stg_reviews') }} r ON i.order_id = r.order_id
GROUP BY 1, 2, 3