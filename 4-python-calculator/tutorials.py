# Basic Calclator app.

def sum(a,b):
    return a + b

def sub(a,b):
    return a - b

def mul(a,b):
    return a * b

def div(a,b):
    return a / b

num1 = int(input('Enter num 1: '))
num2 = int(input('Enter num 2: '))
operator = input('Enter opration')

if operator == '+':
    print(sum(num1, num2))

elif operator == '-':
    print(sub(num1, num2))

elif operator == '*':
    print(mul(num1, num2))

elif operator == '/':
    print(div(num1, num2))
