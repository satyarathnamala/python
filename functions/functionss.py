def fun():
    print("welcome to GFG")
fun()

def evenodd(number):
    if ( number % 2 == 0 ):
        print(f'Number passed is {number} and it is even number')
        return("even")
    else:
        print(f'Number passed is {number} and it is odd number')
        return('odd')
evenodd(10)
print(evenodd(1001))

def printnames(name, age):
    print(f'Hi, myname is {name}')
    print(f'My Age is {age}')

printnames('satya', '20')
printnames('20', 'satya')

def custom_function(*args, **kwargs):
    print("Non-Keyword Arguments (*args):")
    for arg in args:
        print(arg)
    
    print("Keyword Arguments (*kwargs)")
    for key,value in kwargs.items():
        print(f"{key} == {value}")

custom_function('hey', 'welcome', first='Geeks', mid='for', last='Geeks')
custom_function('hey', 'welcome')


def f1():
    s = "I love cricket"
    def f2():
        print(s)
    f2()
f1()

def sq_value(num):
    return num**2

print(sq_value(20))
print(sq_value(-10))

def myfun(x):
    x[0]=20
b = [10, 11, 12, 13]
myfun(b)
print(b)

def myfun2(x):
    x = 20
x = 10
myfun2(x)
print(x)


varq = 10

def fun():
    pass

fun() # Call the function


