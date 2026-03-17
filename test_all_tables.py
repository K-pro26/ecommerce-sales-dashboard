# fichier : test_all_tables.py

import pandas as pd
import psycopg2

# 1️⃣ Connexion à PostgreSQL
conn = psycopg2.connect(
    dbname="ecommerce_sales_intelligence",
    user="postgres",
    password="Datapro2026",  # ton mot de passe
    host="localhost",
    port="5432"
)

# 2️⃣ Liste des tables à tester
tables = ['customers', 'products', 'orders', 'order_items']

# 3️⃣ Boucle pour récupérer et afficher 5 lignes de chaque table
for table in tables:
    print(f"\n===== Table : {table} =====")
    df = pd.read_sql(f"SELECT * FROM {table} LIMIT 5", conn)
    print(df)

# 4️⃣ Fermer la connexion
conn.close()
