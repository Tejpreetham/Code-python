
list_main = [0]
e = 0
while  list_main[e] != "X":
    list_main.append(input("enter a number. enter X when you want to stop entering numbers "))
    list_main[e] = int(list_main[e])
    e += 1
list_main.pop(0)
list_main.pop()
print(min(list_main))
print(max(list_main))