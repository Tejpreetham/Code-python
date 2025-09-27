inp = int(input("Enter a number:"))
m = 10
r = 0 
rfix = 0
d = 0
b = m/10
while inp != 0:
    d = inp % m
    rfix = d/b
    r += rfix
    print(int(rfix))
    m = m * 10
    inp = inp - d
    b = b * 10
print(f"the result is {int(r)}")