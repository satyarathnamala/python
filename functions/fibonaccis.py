def fiboniacci(number):
    if number == 0:
        return 0
    elif number == 1:
        return 1
    else:
        return fiboniacci( number - 1 ) + fiboniacci ( number - 2)

print(fiboniacci(15))