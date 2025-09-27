
def add(a,b):
        return(a+b)

def sub(d,e):
        return(d-e)
    

def multi(g,h,):
        return(g*h)

def divi(j,k):
        return(j/k)

def mod(m,n):
        return(m%n)

n = input("Enter 1 (adittion), 2 (subtraction), 3 (multiplication), 4 (division) , or 5 (Modulus):")    
x = int(input("Enter a number:"))
y = int(input("Enter another number:"))
if n == "1":
        r=add(x,y)
if n == "2":
        r=sub(x,y)
if n == "3":
        r=multi(x,y)
if n == "4":
        r=divi(x,y)
if n == "5":
        r=mod(x,y)
print(r)