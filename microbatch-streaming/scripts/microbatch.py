import pandas as pd
import time

chunk_size = 50

revenue = 0
orders = 0

for chunk in pd.read_csv("data/orders.csv", chunksize=chunk_size):

    revenue += chunk["amount"].sum()
    orders += len(chunk)

    avg = revenue / orders

    print("\nRevenue:", revenue)
    print("Orders:", orders)
    print("Average:", round(avg, 2))

    time.sleep(2)