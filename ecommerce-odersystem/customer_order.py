
raw_order = {
    "customer_id": "1042",
    "quantity":    "3",
    "price":       "29.99",
    "is_member":   "true",
    "discount":    "0.10",
}

customer_id = int(raw_order["customer_id"])
quantity = int(raw_order["quantity"])
price = float(raw_order["price"])
is_member = raw_order["is_member"].lower() == "true"

print(f"customer id : {customer_id}, price : {price} , quantity : {quantity} and is member {is_member}")

discount = raw_order.get("discount")
print(f"discount rate is : {discount}")