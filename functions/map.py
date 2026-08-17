### Key pointers ###
# Map applies to every element of one or more itereables.
# Returns mapped iterables
# used for element wise operations.
# often replaces explicit loops with shorte and more readable code.



s = ['1','2','3','4','5','6','7','8','9','10']
print(type(s))
print(type(s[0]))

res = list(map(int, s))
print(res)
print(type(res))
print(type(res[0]))

### Doubling

def double(i):
    return i * 2 
def tripe(i):
    return i*3
a = ['2', '4', '6', '8']
print(type(a[0]))
a1 = list(map(int,a))
print(type(a1[0]))
print(a1)
resp = list(map(double ,a1))
print(resp)
resp3 = list(map(tripe, a1))
print(resp3)


## map with lambda

a2=[1, 2, 3, 4]
resp4 = list(map(lambda x: x ** 2, a2))
print(resp4)

x = [1,2,3,4]
y = [5,6,7,8]

resp5 = list(map(lambda x,y: x+y, x,y))
print(resp5)

num = (1,2,4)
resp6 = tuple(map(lambda x: x ** 3, num))
print(resp6)

fruits = ['apple', 'mango', 'cherry']
resp7 = map(str.upper, fruits)
print(list(resp7))

words = ['banana', 'orange', 'dragon fruit']
resp8 = map(lambda x: x[0], words)
print(list(resp8))

s = [ ' hello ', ' world ', ' ! ']
resp9 = map(str.strip, s)
print(list(resp9))


celsius = [0, 20, 37, 45]
fahrenheit = map(lambda c: (c * 9/5) + 32, celsius)
print(list(fahrenheit))