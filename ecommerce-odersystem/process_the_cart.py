import clean_customer_data as ccd
import customer_order as co

cart = [
    {"product": "Headphones",  "price": 29.99, "qty": 2, "in_stock": True},
    {"product": "Phone Case",  "price":  8.49, "qty": 1, "in_stock": True},
    {"product": "USB Hub",     "price": 19.99, "qty": 1, "in_stock": False},
    {"product": "Laptop Stand","price": 34.99, "qty": 1, "in_stock": True},
]

print(f"{len(cart)} in the cart")

for items in cart:
    line_total = items["price"] * items["qty"]
    print(f"{items["product"]:20s} ${line_total:.2f}")

product_names = [items["product"] for items in cart]
print(product_names)

items_instock = [items["in_stock"] for items in cart if items["in_stock"]]
print(f"{len(items_instock)} items available for shipment")

line_total = [items["price"] * items["qty"] for items in cart if items["in_stock"]]
print(line_total)
sum_line_total  = sum(line_total)
print(f"Sum of all the lines total : {sum_line_total}")

for i, items in enumerate(cart, start=1):
    status = "Tick" if items["in_stock"] else "Out of Stock"
    print(f"{i}. {items["product"]:20s} {status}")

discounts = [0.10, 0.05, 0.0, 0.15]

for items, disc in zip(cart, discounts):
    discounts = items["price"] * (1 - disc)
    print(f" {items["product"]:20s} was ${items["price"]:.2f} --> discount price is {discounts:.2f}")

sorted_cart = sorted(cart, key=lambda item: items["price"] , reverse=True)
for items in sorted_cart:
    print(f" ${items["price"]} {items["product"]}")