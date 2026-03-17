# fichier : ecommerce_dashboard.py

import pandas as pd
import psycopg2
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 1️⃣ Créer le dossier images s'il n'existe pas
os.makedirs("images", exist_ok=True)

# 2️⃣ Connexion à PostgreSQL
conn = psycopg2.connect(
    dbname="ecommerce_sales_intelligence",
    user="postgres",
    password="Datapro2026",  # ton mot de passe
    host="localhost",
    port="5432"
)

# 3️⃣ Charger les tables
customers = pd.read_sql("SELECT * FROM customers", conn)
products = pd.read_sql("SELECT * FROM products", conn)
orders = pd.read_sql("SELECT * FROM orders", conn)
order_items = pd.read_sql("SELECT * FROM order_items", conn)

# 4️⃣ Top 3 produits par pays
orders_products = order_items.merge(orders, on="order_id").merge(customers, on="customer_id").merge(products, on="product_id")
top_products = orders_products.groupby(['country','product_name']).quantity.sum().reset_index()
top_products = top_products.sort_values(['country','quantity'], ascending=[True,False]).groupby('country').head(3)

plt.figure(figsize=(10,6))
sns.barplot(data=top_products, x='country', y='quantity', hue='product_name')
plt.title("Top 3 produits par pays")
plt.tight_layout()
plt.savefig("images/top3_products.png")
plt.close()

# 5️⃣ Chiffre d'affaires par catégorie
order_items['total_price'] = order_items['quantity'] * order_items['price']
orders_products_category = order_items.merge(products, on="product_id")
revenue_category = orders_products_category.groupby('category')['total_price'].sum().reset_index()

plt.figure(figsize=(8,5))
sns.barplot(data=revenue_category, x='category', y='total_price', palette='Set2')
plt.title("Chiffre d'affaires par catégorie")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/revenue_by_category.png")
plt.close()

# 6️⃣ Nombre de commandes par pays
orders_country = orders.merge(customers, on="customer_id")
orders_count = orders_country.groupby('country')['order_id'].count().reset_index().rename(columns={'order_id':'order_count'})

plt.figure(figsize=(8,5))
sns.barplot(data=orders_count, x='country', y='order_count', palette='Set3')
plt.title("Nombre de commandes par pays")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("images/orders_by_country.png")
plt.close()

# 7️⃣ Fermer la connexion
conn.close()

print("✅ Dashboard généré et graphiques sauvegardés dans le dossier images/")
