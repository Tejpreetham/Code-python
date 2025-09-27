exp = input("enter an expression without spaces:")
a = 0
b = 0
c = 0
o = ""
e = 0
while e + 2 < len(exp):
    a = int(exp[e])
    b = int(exp[e + 2])
    o = exp[e + 1]
    c = 0
    if o == "/":
        c += a / b
    if o == "*":
        c += a * b
    if o == "+":
        c += a + b
    if o == "-":
        c += a - b
    exp = exp.replace(exp[e:e+3],str(c))
print(c)