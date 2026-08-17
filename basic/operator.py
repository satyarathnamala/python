print (f"Arithmentic operations")
a = 10
b = 20
print(f"addition:", a + b )
print(f"subraction:", a - b )
print(f"multiplication:", a * b )
print(f"division", a / b )
print(f"floor division", a // b )
print(f"modulus:", a % b )
print(f"exponential:", a ** b )

print (f"comparision operations")

print(f"greater than", a > b )
print(f"lesser than", a < b )
print(f"equal to", a == b )
print(f"not equal to", a != b )
print(f"greater than equal", a >= b )
print(f"lesser than equal", a <= b )

print (f"logical operations")

print(f"and", a and b )
print(f"or", a or b )
print(f"nor", not b )
print(bool(a and b))
print(bool(a or b))
print(not a)

print(f"bitwise operator")
print( a & b )
print(a | b)
print(~a)
print(a ^ b)
print(a >> 2)
print(a << 2)

print(f"assigment operator")
b = a
print(b)
b += a
print(b)
b -= a
print(b)
b *= a
print(b)
b <<= a
print(b)

print(f"identity operator")
print( a is not b )
print (a is b )

print(f"member operator")
x = 20
y = [ 10, 20, 30, 40, 50]
if ( x not in y):
    print("x is not in the list")
else:
    print("x is in the list")
