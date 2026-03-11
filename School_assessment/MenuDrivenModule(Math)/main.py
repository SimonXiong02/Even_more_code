#This program imports Math util module to calculate exponents of numbers

# import numbers
import math_util

print("1. Square")
print("2. Cube")
print("3. is_even")
print("4. factorial")
print("5. sum_list")

#Asking user inputs
choice = int(input("Enter choice : "))
# num = int(input("Enter number : "))

#Using Condition for choices
if choice == 1:
    num = int(input("Enter number : "))
    print("Square : ", math_util.square(num))
elif choice == 2:
    num = int(input("Enter number : "))
    print("Cube : ", math_util.cube(num))
elif choice == 3:
    num = int(input("Enter number : "))
    print("is_even : ", math_util.is_even(num))
elif choice == 4:
    num = int(input("Enter number : "))
    print("factorial : ", math_util.factorial(num))
elif choice == 5:
    user_input = input("Enter numbers separated by spaces : ")
    numbers = list(map(int, user_input.split()))
    result = math_util.sum_list(numbers)
    print("Sum:", result)
else:
    print("Invalid choice")