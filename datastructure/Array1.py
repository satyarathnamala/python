
a = [1, "satya", [3.14 , "World"]]
a.append('Rose')
print(a)

import numpy as np
a = np.array([1,2,3,4])
print(a*2)


res = np.array([[1,2],[3,4]])
print(res*2)

import array as arr
a = arr.array('i', [1,2,3])
print(a[0])
a.append(5)
print(a)

### 'b' Signed Character is 1 bytes 
### 'i' Signed in is 4 bytes 
### 'f' Float is 4 bytes
### 'd' double is 8 bytes

## Create an Array:
import array as arr
a = arr.array('i', [1,2,3,4])
for i in range(0, 3):
    print("\n", a[i], end=" ")

ar = arr.array('f',[1,2,3,4])
for i in range(0,3):
    print("\n", ar[i], end=" ")

### Adding the element

import array as arr
a = arr.array('i', [1,2,3])
print(*a)
a.insert(1,4)
print(a)
print(*a)

### Accessing Array elements
import array as arr
a = arr.array('i', [1,2,3,4,5,6])
print(a[0])
print(a[3])

b = arr.array('d',[1,2,3,4,5,6,7])
print(b[0])
print(b[4])

### removing the array elements
a.remove(1)
print(a)

a.pop()
print(a)

### slicing the arrary

a = [1,2,3,4,5,6,7,8,9,10,10]
b = arr.array('i', a)

res = b[3:8]
print(res)
res = b[::-1]
print(res)
res = b[:]
print(res)
res = b[5:]
print(res)

### searching elements

print(a.index(2))
print(a.index(1))

### Updating an element

a[2]=20
print(a)
a[4]=8
print(a)

### operating an array

count = a.count(10)
print(count)

a.reverse()
print(*a)

a.extend([11,12,13,14,15])
print(*a)
