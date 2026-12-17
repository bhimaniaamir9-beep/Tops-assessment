from functools import reduce
import json


APP_NAME = "MidnightMunch"
DELIVERY_ZONE = "Ahmedabad Campus Hostel & PG Zone"


def calculate_amount(quantity, price):
    return quantity * price


def calculate_discount(amount, rate):
    return amount * rate


class Order:
    def __init__(self, order_id, item_name, quantity, unit_price):
        self.order_id = order_id
        self.item_name = item_name
        self.quantity = quantity
        self.unit_price = unit_price

    def calculate_total(self):
        return calculate_amount(self.quantity, self.unit_price)

    def display_details(self):
        print(
            f"Order {self.order_id}: {self.item_name}, "
            f"Quantity={self.quantity}, Unit Price=Rs.{self.unit_price}"
        )


class DiscountedOrder(Order):
    def __init__(self, order_id, item_name, quantity, unit_price, discount_rate):
        super().__init__(order_id, item_name, quantity, unit_price)
        self.discount_rate = discount_rate

    def calculate_total(self):
        gross_amount = super().calculate_total()
        discount = calculate_discount(gross_amount, self.discount_rate)
        return gross_amount - discount


def load_orders(filename):
    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = file.readlines()
    except FileNotFoundError:
        print(f"Error: Missing file '{filename}'.")
        return []

    if not lines:
        return []

    headers = [value.strip() for value in lines[0].strip().split(",")]
    records = []

    for line_number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue

        values = [value.strip() for value in line.strip().split(",")]

        if len(values) != len(headers):
            print(f"Warning: Skipping row {line_number} because it has invalid columns.")
            continue

        try:
            record = dict(zip(headers, values))
            record["Order_ID"] = int(record["Order_ID"])
            record["Quantity"] = int(record["Quantity"])
            record["Unit_Price"] = int(record["Unit_Price"])
            record["Item"] = record["Item"].strip().title()
            record["Category"] = record["Category"].strip().title()
            record["Status"] = record["Status"].strip().title()
            records.append(record)
        except (ValueError, KeyError) as error:
            print(f"Warning: Skipping row {line_number} due to invalid data: {error}")

    return records


print(f"Welcome to {APP_NAME}! Delivery Zone: {DELIVERY_ZONE}")

import os

base_directory = os.path.dirname(os.path.abspath(__file__))
input_filename = os.path.join(base_directory, "orders.csv")
processed_filename = os.path.join(base_directory, "processed_orders.csv")
summary_filename = os.path.join(base_directory, "summary.json")

orders = load_orders(input_filename)
total_number_of_orders = len(orders)

print("\n--- Task 1: Cleaned Order Records ---")
for order in orders:
    print(
        f"{order['Order_ID']} | {order['Item']} | {order['Category']} | "
        f"{order['Quantity']} | Rs.{order['Unit_Price']} | {order['Status']}"
    )

print(
    "\nTypes:",
    type(APP_NAME).__name__,
    type(total_number_of_orders).__name__,
    type(DELIVERY_ZONE).__name__,
)

# Task 2: lists, tuple, dictionary and set.
order_ids = [order["Order_ID"] for order in orders]
order_ids.append(111)
order_ids.extend([112, 113])
order_ids.pop()

app_details = (APP_NAME, DELIVERY_ZONE)
item_prices = {}
categories = set()

for order in orders:
    item_prices.setdefault(order["Item"], order["Unit_Price"])
    categories.add(order["Category"])

print("\n--- Task 2: Data Structures ---")
print("Order ID list:", order_ids)
print("App tuple:", app_details)
print("Item dictionary:", item_prices)
print("Unique categories:", categories)

# Task 3: status counts and order amounts.
status_counts = {"Completed": 0, "Pending": 0, "Cancelled": 0}
highest_value_order = None

print("\n--- Task 3: Order Details and Status Counts ---")
for order in orders:
    amount = calculate_amount(order["Quantity"], order["Unit_Price"])
    status = order["Status"]

    if status == "Completed":
        status_counts["Completed"] += 1
        print(f"Order {order['Order_ID']}: Rs.{amount} - Completed")
    elif status == "Pending":
        status_counts["Pending"] += 1
        print(f"Order {order['Order_ID']}: Rs.{amount} - Pending")
    elif status == "Cancelled":
        status_counts["Cancelled"] += 1
        print(f"Order {order['Order_ID']}: Rs.{amount} - Cancelled")
    else:
        print(f"Order {order['Order_ID']}: Rs.{amount} - Unknown Status")

    if highest_value_order is None or amount > highest_value_order["Amount"]:
        highest_value_order = {"Order_ID": order["Order_ID"], "Item": order["Item"], "Amount": amount}

print("Status counts:", status_counts)
if highest_value_order:
    print(
        "Highest-value order:",
        f"#{highest_value_order['Order_ID']} {highest_value_order['Item']} "
        f"- Rs.{highest_value_order['Amount']}",
    )

# Task 4: functions, lambda, filter and reduce.
completed_orders = list(filter(lambda order: order["Status"] == "Completed", orders))
print("\nCompleted orders retrieved with filter():")
for order in completed_orders:
    print(order["Order_ID"], "-", order["Item"])

processed_records = []
for order in orders:
    amount_by_lambda = (lambda quantity, price: quantity * price)(
        order["Quantity"], order["Unit_Price"]
    )
    discount = 0

    if order["Status"] == "Completed" and amount_by_lambda > 400:
        discount = calculate_discount(amount_by_lambda, 0.10)

    final_amount = amount_by_lambda - discount
    processed_records.append(
        {
            "Order_ID": order["Order_ID"],
            "Item": order["Item"],
            "Category": order["Category"],
            "Quantity": order["Quantity"],
            "Unit_Price": order["Unit_Price"],
            "Status": order["Status"],
            "Total_Amount": amount_by_lambda,
            "Discount": discount,
            "Final_Payable": final_amount,
        }
    )

completed_amounts = [
    record["Final_Payable"]
    for record in processed_records
    if record["Status"] == "Completed"
]
gross_completed_amounts = [
    record["Total_Amount"]
    for record in processed_records
    if record["Status"] == "Completed"
]

net_completed_revenue = reduce(lambda total, amount: total + amount, completed_amounts, 0)
gross_completed_revenue = reduce(
    lambda total, amount: total + amount, gross_completed_amounts, 0
)

print("\n--- Task 4: Revenue and Discounts ---")
for record in processed_records:
    if record["Status"] == "Completed":
        print(
            f"Order {record['Order_ID']}: Amount=Rs.{record['Total_Amount']}, "
            f"Discount=Rs.{record['Discount']}, "
            f"Final Payable=Rs.{record['Final_Payable']}"
        )
print(f"Gross completed revenue: Rs.{gross_completed_revenue}")
print(f"Net completed revenue after discounts: Rs.{net_completed_revenue}")

# Task 5: processed CSV and JSON.
processed_headers = [
    "Order_ID",
    "Item",
    "Category",
    "Quantity",
    "Unit_Price",
    "Status",
    "Total_Amount",
    "Discount",
    "Final_Payable",
]

try:
    with open(processed_filename, "w", encoding="utf-8") as file:
        file.write(",".join(processed_headers) + "\n")
        for record in processed_records:
            values = [str(record[header]) for header in processed_headers]
            file.write(",".join(values) + "\n")
except OSError as error:
    print(f"Error: Could not write processed CSV: {error}")

completed_records = [
    record for record in processed_records if record["Status"] == "Completed"
]
if completed_records:
    highest_completed = max(completed_records, key=lambda record: record["Total_Amount"])
else:
    highest_completed = None

item_counts = {}
for order in orders:
    item_name = order["Item"]
    item_counts[item_name] = item_counts.get(item_name, 0) + 1

most_frequent_item = max(item_counts, key=lambda item: item_counts[item]) if item_counts else "None"

summary = {
    "app_name": APP_NAME,
    "delivery_zone": DELIVERY_ZONE,
    "total_orders": total_number_of_orders,
    "status_counts": status_counts,
    "completed_orders": status_counts["Completed"],
    "gross_completed_revenue": gross_completed_revenue,
    "total_revenue": gross_completed_revenue,
    "net_completed_revenue_after_discounts": net_completed_revenue,
    "highest_value_completed_order": {
        "order_id": highest_completed["Order_ID"] if highest_completed else None,
        "item": highest_completed["Item"] if highest_completed else None,
        "amount": highest_completed["Total_Amount"] if highest_completed else 0,
    },
    "most_frequently_ordered_item": {
        "item": most_frequent_item,
        "count": item_counts.get(most_frequent_item, 0),
    },
}

try:
    with open(summary_filename, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)
except OSError as error:
    print(f"Error: Could not write summary JSON: {error}")

# Task 6: object-oriented programming.
print("\n--- Task 6: Order Objects ---")
order_object_1 = Order(101, "Paneer Tikka Wrap", 2, 180)
order_object_2 = Order(102, "Cold Coffee", 3, 120)

order_object_1.display_details()
print(f"Order 101 total: Rs.{order_object_1.calculate_total()}")
order_object_2.display_details()
print(f"Order 102 total: Rs.{order_object_2.calculate_total()}")

discounted_object = DiscountedOrder(104, "Veg Burger Combo", 2, 220, 0.10)
discounted_object.display_details()
gross_amount = discounted_object.quantity * discounted_object.unit_price
discount_amount = calculate_discount(gross_amount, discounted_object.discount_rate)
print(f"Discounted Order gross amount: Rs.{gross_amount}")
print(f"Discount: Rs.{discount_amount}")
print(f"Discounted Order final amount: Rs.{discounted_object.calculate_total()}")

# Task 7: final night report.
print("\n--- Final Night Report ---")
print(f"Total number of orders: {total_number_of_orders}")
print(f"Completed orders: {status_counts['Completed']}")
print(f"Pending orders: {status_counts['Pending']}")
print(f"Cancelled orders: {status_counts['Cancelled']}")
print(f"Total revenue from completed orders: Rs.{gross_completed_revenue}")
print(f"Net payable after discounts: Rs.{net_completed_revenue}")
if highest_completed:
    print(
        "Highest-value completed order: "
        f"#{highest_completed['Order_ID']} {highest_completed['Item']} "
        f"- Rs.{highest_completed['Total_Amount']}"
    )
print(
    f"Most frequently ordered item: {most_frequent_item} "
    f"({item_counts.get(most_frequent_item, 0)} orders)"
)
print(f"\nProcessed file created: {processed_filename}")
print(f"Summary JSON created: {summary_filename}")
