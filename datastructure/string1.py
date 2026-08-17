a = 'SRR'
b = "satyarathnamala"
print(a)
print(b)

s = """ I am learning 
Python String concept"""
print(s)

s = '''I'm a 
python learner'''
print(s)

### character check based on position
s = 'ABCDEF'
print(s[0])
print(s[4])
print(s[-3])
print(s[-5])

### String slice
s = 'ABCDEF'
print(s[1:4])
print(s[:3])
print(s[3:])
print(s[::-1])


## looping though string
s = 'ABCDEF'
for char in s:
    print(char)

####

s = 'aBCDEFG'
s = 'A' + s[1:]
print(s)

print(len(s))
print(s.lower())

a = '   test   '
print(len(a))
print(a.strip())
print(len(a.strip()))

s1 = 'Hello '
s2 = "World"

print(s1 + " " + s2)
print( s1 * 3 )

age = 22
print(f"Name: {s1}, Age: {s2}")

print("Hell" in s1)