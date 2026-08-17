### Key pointers ###
# Accumaulator and reeduces does same job but acculaulator returns intermediate results while reduce only return final result.

from itertools import accumulate
from operator import add

a = [1,2,3,4,5]
res = accumulate(a, add)
print(list(res))