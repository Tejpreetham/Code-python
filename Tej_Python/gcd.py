a = int(input("Enter a number"))
b = int(input("Enter another number"))
r =  0
if a > b:
    r = a % b
    while a % r != 0:
        r = a % r
    print(f"The G.C.D. of {a} and {b} is {r}")
elif b > a:
    r = b % a
    while b % r != 0:
        r = b % r
    print(f"The G.C.D. of {a} and {b} is {r}")