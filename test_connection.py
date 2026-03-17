import pandas as pd
import psycopg2

conn = psycopg2.connect(
    dbname="ecommerce_sales_intelligence",
    user="postgres",
    password="Datapro2026",  # ton mot de passe
    host="localhost",
    port="5432"
)

df_orders = pd.read_sql("SELECT * FROM orders", conn)
print(df_orders.head())

conn.close()
