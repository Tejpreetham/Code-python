x = float(input("Enter a number:"))
y = float(input("Enter another number:"))
z = input("Enter 1 (adittion), 2 (subtraction), 3 (multiplication), 4 (division) , or 5 (Modulus):")
if z == "1":
    print(f"The result is {x+y}")
if z == "2":
     print(f"The result is {x-y}")
if z == "3":
    print(f"The result is {x*y}")
if z == "4":
    print(f"The result is {x/y}")
if z == "5":
    print(f"The result is {x%y}")    