### Key pointers ###
# reduce function applies a function cumulative to the elements of an iterable and returns a single values.
# it processes elemmnent step-by-step, combine two elements at a time uintil only one resiolt remains.


from functools import reduce
import operator

list = ['geeks', 'for', 'geeks']
r = reduce(lambda x,y: x + " " + y, list)
print(r)

a = [2,4,6,8]
r1 = reduce(lambda x,y: x + y, a)
print(r1)

a1 = [5, 9, 3, 12, 7]
r2 = reduce(lambda x, y: x if x > y else y, a1)
print(r2)
r3 = reduce(lambda x, y : x if x < y else y, a1)
print(r3)

a2 = [2, 3, 4 ,5 , 6]
print(reduce(operator.add, a2))
print(reduce(operator.mul, a2))
print(reduce(operator.add, ["geeks", " ", "for", " ", "geeks"]))

