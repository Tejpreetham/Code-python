class rectangle: 
    def __init__(self,l,b):
        self.l = l
        self.b = b
    def a(self):
        print(self.l * self.b)
    def p(self):
        print(2 * self.l + self.b * 2)
r1 = rectangle(1,2)
r1.p()
r1.a()