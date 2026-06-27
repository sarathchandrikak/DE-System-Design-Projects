import pandas as pd

df = pd.read_csv("data/orders.csv")

total_revenue = df["amount"].sum()
total_orders = len(df)
average_order_value = df["amount"].mean()

top_customers = (
    df.groupby("customer_id")["amount"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\nRevenue")
print(total_revenue)

print("\nOrders")
print(total_orders)

print("\nAverage Order Value")
print(round(average_order_value, 2))

print("\nTop Customers")
print(top_customers)