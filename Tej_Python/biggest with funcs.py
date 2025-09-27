def f(b, x, e, l ):
    list_main = [0,0,0]
    print(list_main[-1])
    while  list_main[e] != "a":
        list_main.append(input("enter a number. enter a when you want to stop entering numbers "))
        e += 1

    l = len(list_main) - 1

    list_main.remove("a")
    e = 0
    while e < l:
        x = int(list_main[e])
        if  x > b:
            b = x
        e += 1
    print(b)

f( b = 0,x = 0,e = 2,l = 0)