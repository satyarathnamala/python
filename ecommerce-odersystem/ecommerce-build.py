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


order = {
    "order_id":    "ORD-1042",
    "customer":    clean_name,
    "city":        city,
    "items":       in_stock_items,
    "total":       cart_total,
    "is_member":   is_member,
}

print(f"{order["order_id"]}, {order["customer"]}, ${order["total"]:.2f}")

print(order.get("items"))
print(order.get("total"))
promo_code = order.get("promo_code", None)
gift_message  = order.get("gitf_message", None)
print(f"promo code : {promo_code} , gift message: {gift_message}")

catalogue_list = [
    ("Headphones",   29.99, "Electronics"),
    ("Phone Case",    8.49, "Accessories"),
    ("Laptop Stand", 34.99, "Electronics"),
]

catalogue = {name: {"price": p, "category": c} for name, p,c in catalogue_list} 
catalogue_new = {name: {"price" : p , "category": c} for name , p, c in catalogue_list }
print(catalogue_new)
print(catalogue_new["Headphones"])

print("=============")
product_lookup = "Headphones"
print({product_lookup})
if product_lookup in catalogue:
    info = catalogue[product_lookup]
    print(info)
    print(f"{product_lookup}: {info['price']:.2f} [{info['category']}]")

shipping_info = {"city": "Bangalore", "pin": "560001", "courier": "BlueDart"}
full_order = {**order, **shipping_info}
print(full_order)
print(full_order["courier"])

processed_ids = {"ORD-1001", "ORD-1002", "ORD-1042", "ORD-1099"}
new_id = "ORD-1043"
if new_id in processed_ids:
    print(f"Duplicate!! {new_id} already processes.")
else:
    processed_ids.add(new_id)
    print(f"order added successfully : {new_id} complete set is {processed_ids}")

from collections import defaultdict
orders_by_city = defaultdict(int)
cities_log = ["Bangalore", "Chennai", "Bangalore", "Mumbai", "Chennai", "Bangalore"]

for c in cities_log:
    orders_by_city[c] += 1
print(dict(orders_by_city))

def apply_discounts(price, discount_rate=0.0):
    return round(price * (1 - discount_rate), 2)
print(apply_discounts(29.99))
print(apply_discounts(29.99, 0.10))

def add_tax(price, * , tax_rate=0.18, include_label=False):
    taxed = round(price * ( 1 + tax_rate), 2)
    return f"${taxed:.2f} (inc.tax)" if include_label else taxed
print(add_tax(29.99))
print(add_tax(29.99, include_label=True))


def cart_total(*price):
    return round(sum(price), 2)
print(cart_total(29.99, 8.49, 34.99))
print(cart_total(19.99))

def build_receipt(order_id, total, **extras):
    print(f"Extras: {extras}")
    lines = [f"Order: {order_id}", f"Total: ${total:.2f}"]
    for key, value in extras.items():
        lines.append(f"{key.title()} : {value}")
        print(f"{lines}")
    return "\n".join(lines)


print(build_receipt("ORD-1042", 73.47, courier="BlueDart", eta="2 Days"))

prices  = [29.99, 8.49, 19.99, 34.99]
discounted = list(map( lambda p: round(p * 0.9, 2), prices))
expensive =  list(filter(lambda p: p > 20, prices))
print(prices)
print(discounted)
print(expensive)

def make_discounts(rate):
    def apply(price):
        return round(price * ( 1- rate),2)
    return apply

member_price = make_discounts(0.15)
standard_price = make_discounts(0.05)

print(member_price(29.99))
print(standard_price(29.99))


def final_price(price, qty, discount_rate = 0.0, tax_rate = 0.18):
    subtotal = price * qty
    after_disc = apply_discounts(subtotal, discount_rate)
    return add_tax(after_disc, tax_rate=tax_rate)

print(f"Member price: ${final_price(29.99, 2, discount_rate=0.15):2f}")
print(f"standard ${final_price(29.99,2):.2f}")


catalogue_csv = "name,price,category,stock\nHeadphones,29.99,Electronics,150\nPhone Case,8.49,Accessories,320\nUSB Hub,19.99,Electronics,0\nLaptop Stand,34.99,Electronics,85\nCable Organiser,12.99,Accessories,210\n"
with open("catalogue.csv", "w") as f:
    f.write(catalogue_csv)
print("catalogue.csv written")

import csv 
with open("catalogue.csv", "r") as f:
    reader = csv.DictReader(f)
    products = [row for row in reader]
print(products[1])

with open("catalogue.csv", "r") as f:
    reader = csv.DictReader(f)
    catalogue_full = {
        row["name"]: {"price": float(row["price"]), "catalogue": row["category"], "stock": int(row["stock"])} for row in reader 
    }
print(catalogue_full['Headphones'])

try:
    with open("prices2.csv", "r") as f:
        data = f.read()
except FileNotFoundError:
    print("Price file not found using default catalgue.")
    data = ""

bad_rows = []
good_rows = []
raw_prices = ["29.9", "N/A", "8.49", "", "19.99"]

for i, val in enumerate(raw_prices):
    try:
        good_rows.append(float(val))
    except:
        bad_rows.append((i, val))
        print(f" Row {i} : Cannot convert '{val}' -  skipping ")

print(f"Good: {good_rows} | Bad rows: {bad_rows}")

order_log_entry = {
    "order_id": "ORD-1042", "customer": clean_name,
    "total": cart_total,    "city": city
}

with open("order_log.csv", "w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=order_log_entry.keys())
    writer.writeheader()
    writer.writerow(order_log_entry)

print("Order logged")

### Class examples:
class Order:
    def __init__(self, order_id, customer, city):
        self.order_id = order_id
        self.customer = customer
        self.city     = city
        self.items    = []
        self.status   = "pending"
    def add_item(self, name, price, qty):
        self.items.append({"name": name, "price": price, "qty": qty})
        return self
    @property
    def subtotal(self):
        return round(sum(i["price"] * i["qty"] for i in self.item), 2)

    @property
    def total(self):
        return round(self.subtotal * 1.18, 2)

    def __repr__(self):
        return f"Order({self.order_id!r}, customer={self.customer!r}, total=${self.total:.2f})"

    def __len__(self):
        return len(self.items)

o = Order("ORD-1042", "Arjun Kumar", "Bangalore")
o.add_item("Headphones", 29.99, 2).add_item("Phone Case", 8.49, 1).add_item("Laptop Stand", 34.99, 1)
print(o)
print(f"Items: {len(o)}  |  Subtotal: £{o.subtotal}  |  Total (incl. tax): £{o.total}")