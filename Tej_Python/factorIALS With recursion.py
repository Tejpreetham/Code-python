def fact(y):
   if y == 1:
        return (1)
   else:
        return (y * fact(y - 1)) 

n = int(input("enter a number:"))
r = fact(n) 
print(r)