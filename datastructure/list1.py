a = [1,2,3,4]
print(a)

b = ['banana', 'apple', 'pomogranate']
print(b)

c = [1, 2, 3, 4 , 'banana', 'apple', 'sugercane', 'pomogrnate']
print(c)

d = list('GFG')
print(d)

e = list('gfg')
print(e)

### Creating list with repeated elements

f = [2] * 5
print(f)

g = [0] * 10
print(g)

### integnal representation
a = [1,2,3,"python"]
print(a[0])
print(a[-1])

## appening list elements
a = [1, 2, 3, 4, 5]
a.append(6)
print(a)

a.insert(1,2)
print(a)

a.extend([8,9,10] )
print(a)

a[3] = 25
print(a)

a.remove(25)
print(a)

a.remove(2)
print(a)
a.pop()
print(a)

del(a[1])
print(a)
a.clear()
print(a)

### 

a = ['apple', 'banana', 'cherry']
for items in a:
    print(items)

## nested list 
a = [[1,2],2,4]
print(a[0])
print(a[0][1])


li = [1,2,3]
a,b,c = li
print(a)
print(b)
print(c)

### list comprehenssion
a = [2,3,4,5,6]
res=[val ** 2 for val in a]
print(res)