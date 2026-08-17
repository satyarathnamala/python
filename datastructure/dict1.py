
data = {"name": "Jake", "age": 22}
print(data)

a = {'x': 1 , 'y': 20}
print(a)
b = dict(name='sam', age=20)
print(b)

print(b["name"])
del b["name"]
print(b)
b.pop('age')
print(b)

d = {'a': 1, 'b': 2}
for key in d:
    print(key)

for values in d.values():
    print(values)

for key, value in d.items():
    print(key,value)

d = {
    "student": {
        "name": "sam",
        "age": 20
    }
}
print(d["student"]["name"])