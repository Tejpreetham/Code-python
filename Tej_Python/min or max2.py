x = int(input("enter a number"))
y = int(input("enter another number"))
z = int(input("enter another number"))
if x == y and y == z:
    print("the numbers are all the same")
else:    
    if x > y:
        if y > z:
            print(f"{x} is the greatest and {z} is the least")
        elif z > x:
                print(f"{z} is the greatest and {y} is the least")
        else:
            print(f"{x} is the greatest and {y} is the least")
    else:
        if y > z:
            if x > z:
                print(f"{y} is the greatest and {z} is the least")
            else:
                print(f"{y} is the greatest and {x} is the least")
        else:
            print(f"{z} is the greatest and {x} is the least")