def factorial(number):
    if number == 0:
        return 1
    else:
        return number * factorial(number - 1 )
    
print(f"Factorial of the number is", factorial(10))