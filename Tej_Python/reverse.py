x = input("enter a number with 2 or more digets:")
n = len(x) -1
r = ""
while n >= 0:
    r += x[n] 
    n = n - 1
print(r)