### Key pointers ###
# filter() extracts the element from iterable (like list. tuple,set) that satisfy a given condition.
# It works by applying the function for each element.

def start_a(w):
    return w.startswith('a')

li = ['apple', 'ball', 'avacado', 'cherry', 'apricot']
res = filter(start_a, li)
print(list(res))

def even(n):
    return n % 2 == 0
a = [1,2,3,4,5,6]
b = filter(even, a)
print(list(b))

### lambda with filter ###
a = [1,2,3,4,5,6,7,8,9]
b = filter(lambda x: x%3 == 0, a)
print(list(b))

a = ['apple', 'banana', 'cherry', 'kiwi', 'grape']
b = filter(lambda x: len(x) > 5, a)
print(list(b))

### filter to remove all falsy values ###
a = ['apple', '', None, 'banana', 0 , 'cherry']
A = filter(None, a)
print(list(A))