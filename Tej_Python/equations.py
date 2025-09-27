inp = int(input("enter a line stoping point:"))
a = 0
j = 1
i = 1
m = 0
y = 1
while i <= inp:
   while j <= i:
    if j == i:  
        print({j}, end=" ") 
        a += j  
        j += 1
    else:
       print({j}, end=" + ") 
       a += j  
       j += 1
   print(f"= {a}")
   print("\n")
   i += 1
   a = 0
   j = 1   