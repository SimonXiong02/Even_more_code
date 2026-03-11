#This module has functions to calculate exsponents of numbers

def square(n):
    return n*n

def cube(n):
    return n*n*n

def is_even(n):
    return n%2 == 0

def factorial(n):
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

def sum_list(numbers):
    return sum(numbers)