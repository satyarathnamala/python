### Inner functions AKA nested functions ###
# function defined inside another
# used for
    # Encapsulation : hiding helper logic from external access.
    # code organization: Grouping related functionality for cleaner code.
    # Access to outer variables
    # Closurer and Decorators


def fun1(msg):
    def fun2():
        print(msg)
    fun2()
fun1("Hello")

### Scope
#  LEGB - Local --> Enclosed --> Global --> Built-in

def fun1():
    msg = "Geeks for geeks"
    def fun2():
        print(msg)
    fun2()
fun1()

def fun1():
    a = 45
    def fun2():
        nonlocal a
        a=54
        print(a)
    fun2()
    print(a)
fun1()

def fun1(a):
    def fun2():
        print(a)
    return fun2
clousure_func = fun1("Hello, Closure!!!")
clousure_func()

## real world inner function ##

def process_data(data):
    def clean_data():
        return [items.strip() for items in data]
    return clean_data()
print(process_data([" python ", " Inner Function "]))

##
import logging
logging.basicConfig(level=logging.INFO)
def logger(func):
    def wrapper(*args, **kwargs):
        logging.info(f"Executing {func.__name__} with {args}, {kwargs}")
        return func(*args, **kwargs)
    return wrapper

@logger
def add(a,b):
    return a+b
print (add(1,2))