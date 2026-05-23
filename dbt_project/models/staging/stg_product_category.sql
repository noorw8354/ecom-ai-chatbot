SELECT
    product_category_name,
    product_category_name_english
FROM {{ source('main', 'product_category_translation') }}