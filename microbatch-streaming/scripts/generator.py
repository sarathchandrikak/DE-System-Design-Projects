import pandas as pd
import random
from datetime import datetime, timedelta

orders = []

start = datetime.now()

for i in range(1, 1001):
    orders.append({
        "order_id": i,
        "customer_id": random.randint(1000, 1020),
        "amount": random.randint(100, 1000),
        "timestamp": start + timedelta(seconds=i)
    })

df = pd.DataFrame(orders)
df.to_csv("data/orders.csv", index=False)

print(df.head())