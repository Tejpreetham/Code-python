def fact(y):
    z = 1
    m = 1
    while z <= y:
        m = m * z
        z += 1
    return m


x = int(input("enter a stoping point:"))
Tej = fact(x) 
print(Tej)