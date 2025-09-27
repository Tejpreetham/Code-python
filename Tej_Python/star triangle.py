inp = int(input("enter a line stoping point:"))
j = 1
i = 1
while i <= inp:
   while j <= i:
     print(f" " * (inp - i), {j}, end=" ")
     j += 1
   print("\n")
   i += 1
   j = 1