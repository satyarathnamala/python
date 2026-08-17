a = "lambda test"
upper = lambda x: x.upper()
print(upper(a))


check = lambda x: "Positive" if x > 0 else "Negative" if x < 0 else "Zero"
print(check(5))   
print(check(-3))  
print(check(0))

func = [lambda arg=x: arg * 10 for x in range(1,5)]
for i in func:
    print(i())

products = [
    {"name": "Laptop", "price": 1200},
    {"name": "Mouse", "price": 25},
    {"name": "Monitor", "price": 300}
]

# You cannot do: price = products['price'] (This causes an error)

# Instead, lambda creates a "recipe" telling Python how to extract the price for each item
products.sort(key=lambda item: item["price"])

print(products)
# Output: [{'name': 'Mouse', 'price': 25}, {'name': 'Monitor', 'price': 300}, {'name': 'Laptop', 'price': 1200}]
