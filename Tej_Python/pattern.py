amount = int(input("Enter a stoping point"))
N1 = 0
N2 = 1
d = 2
print(N1)
print(N2)
while d <= amount - 1:
    print( N1 + N2 )
    N3 = N1 + N2 
    N1 = N2  
    N2 = N3
    d += 1