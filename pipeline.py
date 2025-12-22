import pandas as pd
import sqlite3

# 1. Ingest
df = pd.read_csv("data/sales.csv")

# 2. Transform
df = df.dropna()
df["order_date"] = pd.to_datetime(df["order_date"])
df["total_amount"] = df["price"] * df["quantity"]

# 3. Load
conn = sqlite3.connect("sales.db")
df.to_sql("sales_orders", conn, if_exists="replace", index=False)
conn.close()

print("Basic data pipeline executed successfully")
