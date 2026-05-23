import duckdb
import os

# Connect to DuckDB (creates ecom.duckdb file if not exists)
conn = duckdb.connect("ecom.duckdb")

# Path to your CSV files
data_path = "data"

# Load each CSV as a table
csv_files = {
    "orders": "olist_orders_dataset.csv",
    "order_items": "olist_order_items_dataset.csv",
    "order_payments": "olist_order_payments_dataset.csv",
    "order_reviews": "olist_order_reviews_dataset.csv",
    "products": "olist_products_dataset.csv",
    "customers": "olist_customers_dataset.csv",
    "sellers": "olist_sellers_dataset.csv",
    "product_category_translation": "product_category_name_translation.csv",
    "geolocation": "olist_geolocation_dataset.csv",
}

for table_name, file_name in csv_files.items():
    file_path = os.path.join(data_path, file_name)
    conn.execute(f"""
        CREATE OR REPLACE TABLE {table_name} AS 
        SELECT * FROM read_csv_auto('{file_path}')
    """)
    count = conn.execute(f"SELECT COUNT(*) FROM {table_name}").fetchone()[0]
    print(f"✅ Loaded {table_name}: {count} rows")

conn.close()
print("\n🎉 All tables loaded into ecom.duckdb")