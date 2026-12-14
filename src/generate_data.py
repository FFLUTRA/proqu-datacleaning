import csv
import random

customers = [
    "Arta Krasniqi",
    "Besnik Hoxha",
    "Drita Berisha",
    "arta krasniqi",
    "BESNIK HOXHA",
    "Arta Krasniqi",
    "arta krasniqi",
    "ARTA KRASNIQI",
    "Arta  Krasniqi",
    "Arta Krasniqi ",
    "Elira Gashi",
    "Gent Shala",
    "Liridona Mustafa",
    "elira gashi",
    "GENT SHALA"
]
dates = [
    "2026-01-05",
    "05/01/2026",
    "Jan 5, 2026",
    "2026-02-10",
    "10/02/2026",
    "Feb 10, 2026",
    "2026-03-15",
    "15/03/2026",
    "Mar 15, 2026",
    "invalid-date"
]

orders = []

for i in range(200):
    order_id = 1001 + i
    customer = random.choice(customers)
    amount_options = [25, 50, 75, 100, "", -20, -50]
    amount = random.choice(amount_options)
    order_date = random.choice(dates)
    orders.append([order_id, order_date, customer, amount])

    if i == 10:
        orders.append([order_id, order_date, customer, amount])
        print("Duplicate added!")
with open("data/raw_orders.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["order_id", "order_date", "customer_name", "amount"])
    writer.writerows(orders)

print("200 orders created successfully!")  
