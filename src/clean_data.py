
import csv
import json
from datetime import datetime

clean_orders = []
rejected_orders = []

seen_order_ids = set()
duplicate_count = 0
invalid_date_count = 0
invalid_amount_count = 0
total_records = 0

date_formats = ["%Y-%m-%d", "%d/%m/%Y", "%b %d, %Y"]

with open("data/raw_orders.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        total_records += 1

        order_id = row["order_id"].strip()

        # Keep the first occurrence of each order ID
        if order_id in seen_order_ids:
            duplicate_count += 1
            print("Duplicate order:", order_id)
            continue

        seen_order_ids.add(order_id)

        # Validate date
        order_date = None

        for date_format in date_formats:
            try:
                order_date = datetime.strptime(
                    row["order_date"].strip(),
                    date_format
                )
                break
            except ValueError:
                continue

        # Validate amount
        amount_text = row["amount"].strip()
        amount = None
        amount_error = None

        try:
            amount = float(amount_text)

            if amount <= 0:
                amount_error = "Amount must be greater than zero"

        except ValueError:
            if amount_text == "":
                amount_error = "Missing amount"
            else:
                amount_error = "Non-numeric amount"

        # Collect all validation errors
        reasons = []

        if order_date is None:
            reasons.append("Invalid date")
            invalid_date_count += 1

        if amount_error:
            reasons.append(amount_error)
            invalid_amount_count += 1

        # Reject invalid orders
        if reasons:
            rejected_orders.append({
                "order_id": order_id,
                "order_date": row["order_date"],
                "customer_name": row["customer_name"],
                "amount": row["amount"],
                "rejection_reason": "; ".join(reasons)
            })
            continue

        # Normalize customer name
        customer_name = " ".join(
            row["customer_name"].split()
        ).title()

        clean_orders.append({
            "order_id": order_id,
            "order_date": order_date.strftime("%Y-%m-%d"),
            "customer_name": customer_name,
            "amount": amount
        })


# Save clean orders
with open("data/clean_orders.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["order_id", "order_date", "customer_name", "amount"]
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(clean_orders)


# Save rejected orders
with open("data/rejected_orders.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = [
        "order_id",
        "order_date",
        "customer_name",
        "amount",
        "rejection_reason"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rejected_orders)


# Calculate monthly revenue
monthly_revenue = {}

for order in clean_orders:
    month = order["order_date"][:7]
    monthly_revenue[month] = (
        monthly_revenue.get(month, 0) + order["amount"]
    )


# Calculate top 5 customers
customer_totals = {}

for order in clean_orders:
    customer = order["customer_name"]
    customer_totals[customer] = (
        customer_totals.get(customer, 0) + order["amount"]
    )

top_customers = sorted(
    customer_totals.items(),
    key=lambda x: x[1],
    reverse=True
)[:5]


# Create quality summary
quality_summary = {
    "total_records": total_records,
    "accepted_orders": len(clean_orders),
    "rejected_orders": len(rejected_orders),
    "duplicate_orders": duplicate_count,
    "invalid_dates": invalid_date_count,
    "invalid_amounts": invalid_amount_count
}

with open("data/quality_summary.json", "w", encoding="utf-8") as file:
    json.dump(quality_summary, file, indent=4)


# Display results
print("\nDATA QUALITY SUMMARY")
print("--------------------")
print("Total records:", total_records)
print("Accepted orders:", len(clean_orders))
print("Rejected orders:", len(rejected_orders))
print("Duplicate orders:", duplicate_count)
print("Invalid dates:", invalid_date_count)
print("Invalid amounts:", invalid_amount_count)

print("\nMONTHLY REVENUE")

for month, revenue in sorted(monthly_revenue.items()):
    print(month, ":", round(revenue, 2))

print("\nTOP 5 CUSTOMERS")

for customer, total in top_customers:
    print(customer, ":", round(total, 2))

print("\nFiles saved successfully!")
