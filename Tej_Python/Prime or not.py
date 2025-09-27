x = int(input("enter a number"))
if x % 2 == 0 or x % 3 == 0 or x % 5 == 0 or x % 7 == 0:
    print(f"{x} is not a prime")
else:
    print(f"{x} is a prime")