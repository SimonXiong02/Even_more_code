#This program can convert different units of measurement very quickly.

import Temperature_util

choice = input("Enter method 1 or 2 : ")

if choice == '1':
    C = int(input("Enter C : "))
    Temperature_util.C_to_F(C)

elif choice == '2':
    F = int(input("Enter F : "))
    Temperature_util.F_to_C(F)
else:
    print("Invalid choice")