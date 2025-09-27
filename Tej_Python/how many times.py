def f(s,c):
    h = 0
    x = ""
    for x in s:
        if x == c:
            h += 1
    print(h)

f(s = input("enter a sentence:"),c = input("enter a charecter:"))