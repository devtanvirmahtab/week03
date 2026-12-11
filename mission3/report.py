import shop_utils

orders = [
    {"id": 101, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 2},
               {"name": "Cap", "price": 200, "qty": 1}]},
    {"id": 102, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 103, "customer": "Rafi", "district": "Dhaka",
     "items": [{"name": "T-shirt", "price": 350, "qty": 1},
               {"name": "Panjabi", "price": 1200, "qty": 1}]},
    {"id": 104, "customer": "Tania", "district": "Sylhet",
     "items": [{"name": "Cap", "price": 200, "qty": 3}]},
    {"id": 105, "customer": "Nila", "district": "Chattogram",
     "items": [{"name": "T-shirt", "price": 350, "qty": 4}]},
]

total_sell_amount  = 0
total_devlivery_amount = 0

print("==============================")
print("========== Report ===========")
print("=============================")

print("Total amout per order")
for x in orders:
    print(f"#{x['id']} → ৳ {shop_utils.order_total(x)}")
    for details in x["items"]:
        total_sell_amount += (details["price"] * details["qty"])
    total_devlivery_amount += shop_utils.delivery_charge(x["district"])

print(f"Total sell {total_sell_amount} + delivery {total_devlivery_amount} = Total Collection {total_sell_amount+total_devlivery_amount}")



