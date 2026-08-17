def fun(*args):
    return sum(args)

print(fun(5, 10, 15))
def fun(**kwargs):
    for k, val in kwargs.items():
        print(k, val)
fun(a=1, b=2, c=3)

def myfun(*argsv):
    for args in argsv:
        print(args)

myfun('Hello', 'Welcome', 'to', 'cricket')

def multiply(*args):
    result = 1
    for a in args:
        result *= a
    return result

print(multiply(2,3,4,5))

def kw_fun(**kwargs):
    for k, val in kwargs.items():
        print(k, '=', val)

kw_fun(first="string", second="is", third="good")


def introduce(**kwargs):
    details=[]
    for k,v in kwargs.items():
        details.append(k + ": " + str(v))
    return ", ".join(details)
print(introduce(Name="Alice", Age=25, city="New York"))

def student_info(*args, **kwargs):
    print("Subjects:", args)
    print("Details:", kwargs)

student_info('Maths', 'Science', 'English', Name='Alice', place="hyderabad", location='unknown')

# arg is collected as the tuple and kwargs is collected as dict
