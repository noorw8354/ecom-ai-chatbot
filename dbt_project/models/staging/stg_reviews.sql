SELECT
    review_id,
    order_id,
    review_score,
    CAST(review_creation_date AS TIMESTAMP) AS review_date
FROM {{ source('main', 'order_reviews') }}