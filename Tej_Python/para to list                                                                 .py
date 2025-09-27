p = input("enter a paragraph:")
l = []
x = ""
for xx in p:
    if xx != " ":
        x += xx
    else:
        l.append(x)
        x = ""
print(l)