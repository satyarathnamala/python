## This application parses the data from the online form.
## Cleans and formats all the fields
## Process a cart of items
## Calculate discounts, taxes and total price
## Build a reusable Order class
## Analyse a month of sales data
## Plot revenue trends

## Format of the payload
#raw_order = {
#    "customer_id": 123,
#    "quantity": 2,
#    "price": 19.99,
#    "is_member": True,
#    "discount_code": "",
#} 

## Assignment with out declearing a type
customer_id = 1042
quantity = 29.99
print(type(customer_id), type(quantity))

## Type can change at any point of time.
x = 10
x = "Hello"
print(x, type(x))

## check the type of unknown value
value = 29.99
print(isinstance(value, int))
print(isinstance(value, (int,float)))

## Parse the raw web form data into a structured format
raw_order = {
    "customer_id": 123,
    "quantity": 2,
    "price": 19.99,
    "is_member": True,
    "discount_code": "",
}

customer_id = int(raw_order["customer_id"])
quantity = int(raw_order["quantity"])
price = float(raw_order["price"])
is_member   = bool(raw_order["is_member"])
discount = raw_order.get("discount_code") or None

print(customer_id, quantity, price, is_member, discount)
print(discount)
print(discount is None)


### Sample 
raw2 = {
    "customer_id": "2048",
    "quantity": "3",
    "price": "29.99",
    "is_member": "false",
    "discount_code": "BLACKFRIDAY"
}

customer_id = int(raw2["customer_id"])
quantity = int(raw2["quantity"])
price = float(raw2["price"])
is_member = bool(raw2["is_member"].lower() == "true")
discount = raw2.get("discount_code") or None

print(customer_id, quantity, price, is_member, discount)
print(discount)
print(discount is None)

### 
name = "  sATYa RATHnamaLA  "
address = "539 lazio cir , debary, florida - 32713"
product = "Wireless Mouse"


### Clean the name
print(name)
clean_name = name.strip().title()
print(clean_name)
first_name = clean_name.split()[0]
last_name = clean_name.split()[1]
print(f"{first_name}")
print(f"{last_name}")

### Clean up the address
parts = [p.strip().title() for p in address.split(",")]
print(parts)
location, city, state, zip_code = parts[0], parts[1] ,parts[2].split("-")[0].strip(), parts[2].split("-")[1].strip()
print(location, city, state, zip_code)

greeting = f"Hello {first_name},\nThank you for your order of {product}.\nYour order will be shipped to {location}, {city}, {state} - {zip_code}."
print(greeting)

total_price = quantity * price
print(f"Total Price: ${total_price:.2f}")

product = "Wireless Mouse(40 mm x 20 mm x 10 mm)"
product_name = product[:product.index("(")].strip()
print(product_name)

### Multiple order example
cart = [
    {"product": "Headphones",   "price": 29.99, "qty": 2, "in_stock": True},
    {"product": "Phone Case",   "price":  8.49, "qty": 1, "in_stock": True},
    {"product": "USB Hub",      "price": 19.99, "qty": 1, "in_stock": False},
    {"product": "Laptop Stand", "price": 34.99, "qty": 1, "in_stock": True},
]
print(f"{len(cart)} items in cart")

for items in cart:
    line_total = items["price"] * items["qty"]
    print(f"{items['product']}, total: ${line_total:.2f}")
product_item =  [items["product"] for items in cart]
print(f"Products in cart: {product_item}")
in_stock_items = [items for items in cart if items["in_stock"]]
print(f"In stock items: {len(in_stock_items)}")

line_total = [items["price"] * items["qty"] for items in cart if items["in_stock"]]
cart_total = sum(line_total)
print(f"Cart total(in stock): ${cart_total:.2f}")


for i, items in enumerate(cart, start=1):
    status = " [✓] In Stock" if items["in_stock"] else " [X] out of stock"
    print(f" {i}. {items['product']}, total: {status}") 

discount_codes = [0.10, 0.15, 0.20]
for items, disc in zip(cart, discount_codes):
    line_total = items["price"] * items["qty"]
    discounted_price = line_total * (1 - disc)
    print(f"{items['product']}, total: ${line_total:.2f}, discounted: ${discounted_price:.2f} with percentrage discount of {disc*100:.0f}%")

sorted_cart = sorted(cart, key=lambda x: x["price"], reverse=True)
for items in sorted_cart:
    line_total = items["price"] * items["qty"]
    print(f"{items['product']}, total: ${line_total:.2f}")
