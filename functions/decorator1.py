### Flexible way to modify oir extend the behaviour of function with out chaging the actual code.
# function that takes another function as argument, returns new function with enhanced functionality
# often used in the scenarios like, logging, authentication, and memorization, allowing us to add functiolity to existing function.

def decorator(func):
    def wrapper():
        print("Before calling the funciton")
        func()
        print("After calling the function")
    return wrapper
@decorator
def greet():
    print("Hello, World!!")
greet()

def decorator1(func):
    def wrapper(*args, **kwargs):
        print("Before Execution")
        result = func(*args, **kwargs)
        print("After Execution")
        return result
    return wrapper

@decorator1
def add(a, b):
    return a + b
print(add(5,3))


def method_decorator(func):
    def wrapper(self, *args, **kwargs):
        print("Before Execution")
        res = func(self, *args, **kwargs)
        print("After execution")
        return res
    return wrapper

class MyClass:
    @method_decorator
    def say_hello(self):
        print("Hello!")
obj = MyClass()
obj.say_hello()
####
def fun(cls):
    cls.class_name = cls.__name__
    return cls
@fun
class person:
    pass
print(person.class_name)

### Employee class

class Employee:
    raise_amount = 1.05
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @classmethod
    def set_raise_amount(cls, amount):
        cls.raise_amount = amount

Employee.set_raise_amount(1.10)
print(Employee.raise_amount)



##

class Circle:
    def __init__(self, radius):
        self._radius = radius

    @property
    def radius(self):
        return self._radius

    @radius.setter
    def radius(self, value):
        if value >= 0:
            self._radius = value
        else:
            raise ValueError("Radius cannot be negative")
    @property
    def area(self):
        return 3.14159 * (self._radius ** 2)
    
c = Circle(5)
print(c.radius)
print(c.area)
c.radius = 10
print(c.area)

## class 
def decor1(func):
    def inner():
        x = func()
        return x * x
    return inner

def decor(func):
    def inner():
        x = func()
        return 2 * x
    return inner

@decor1
@decor
def num():
    return 10

@decor
@decor1
def num2():
    return 10
print(num())
print(num2())
