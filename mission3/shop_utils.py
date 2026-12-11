


def order_total(order):
    total_amoun = 0
    for details in order["items"]:
        print(f"{details["price"]} quentity = {details["qty"]}")
        total_amoun += (details["price"] * details["qty"])
    return total_amoun + delivery_charge(order["district"])

def delivery_charge(district):
    if district == 'Dhaka':
        return 60
    else:
        return 120
