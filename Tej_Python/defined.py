num = int(input("enter a stopping point:"))
inp = input("Enter 1 (adittion), 2 (subtraction), 3 (multiplication), 4 (division) , or 5 (Modulus):")
if inp == "1":
    a = 0
    y = 1
    while y <= num:
        a += y 
        y += 1
    print(a) 
if inp == "2":
    s = 1
    y = 2
    while y <= num:
        s = s - y 
        y += 1
    print(s)
if inp == "3":
    z = 1
    m = 1
    while z <= num:
        m = m * z
        z += 1
    print(m)
if inp == "4":
    z = 1
    d = 1
    while z <= num:
        d = d / z
        z += 1
    print(d)
if inp == "5":
    z = 1
    mod = 1
    while z <= num:
        z += 1
        mod = mod % z
    print(mod)