# analysis.py
import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

# ----------------------------
# STEP 1: Load CSV
# ----------------------------
csv_file = "sample_customers.csv"
df = pd.read_csv(csv_file)

# ----------------------------
# STEP 2: Data cleaning / enhancement
# ----------------------------
# Create a new column to mark active customers
df["is_active"] = df["last_purchase_amount"] > 0

# Optional: create tenure (days since signup)
df["signup_date"] = pd.to_datetime(df["signup_date"])
df["tenure_days"] = (pd.Timestamp.today() - df["signup_date"]).dt.days

# ----------------------------
# STEP 3: PostgreSQL connection
# ----------------------------
# CHANGE THESE to your PostgreSQL credentials
from sqlalchemy import create_engine, text

DB_USERNAME = "postgres"
DB_PASSWORD = "mulk%400506"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "customer_db"

engine = create_engine("postgresql+psycopg2://postgres:mulk%400506@localhost:5432/postgres")




# ----------------------------
# STEP 4: Upload CSV to PostgreSQL
# ----------------------------
df.to_sql("customers", engine, index=False, if_exists="replace")
print("CSV uploaded to PostgreSQL successfully!")

# ----------------------------
# STEP 5: Run sample SQL queries
# ----------------------------
with engine.connect() as conn:
    print("\n--- Average last_purchase_amount ---")
    result = conn.execute(text("SELECT AVG(last_purchase_amount) FROM customers"))
    print(result.fetchone()[0])

    print("\n--- Max loyalty points ---")
    result = conn.execute(text("SELECT MAX(loyalty_points) FROM customers"))
    print(result.fetchone()[0])

# ----------------------------
# STEP 6: Generate charts
# ----------------------------
# Active vs inactive customers
plt.figure(figsize=(6,4))
df["is_active"].value_counts().plot(kind="bar", title="Active vs Inactive Customers")
plt.xlabel("Active")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("active_vs_inactive.png")
plt.close()

# Last purchase amount histogram
plt.figure(figsize=(6,4))
df["last_purchase_amount"].hist(bins=10)
plt.title("Last Purchase Amount Distribution")
plt.xlabel("Amount")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("last_purchase_hist.png")
plt.close()

print("\nCharts saved as PNG files!")
