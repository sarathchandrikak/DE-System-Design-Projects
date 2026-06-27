import pandas as pd
import time

df = pd.read_csv("data/orders.csv")

revenue = 0
orders = 0

customer_totals = {}

for _, row in df.iterrows():

    revenue += row["amount"]
    orders += 1

    customer = row["customer_id"]

    customer_totals[customer] = (
        customer_totals.get(customer, 0)
        + row["amount"]
    )

    avg = revenue / orders

    top_customer = max(
        customer_totals,
        key=customer_totals.get
    )

    print("\nRevenue:", revenue)
    print("Orders:", orders)
    print("Average:", round(avg, 2))
    print("Top Customer:", top_customer)

    time.sleep(1)