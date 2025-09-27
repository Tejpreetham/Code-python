class dad:
    def __init__(self, name,adress):
        self.name = name
        self.adress = adress
    def display(self):
        print(self.name,self.adress)
class kid1(dad):
    pass
class kid2(dad):
    def display(self):
        print(f"my name:{self.name},my adress:{self.adress}")
class kid3(dad):
    def display(self):
        print(f"Hi my name is {self.name},and I live at {self.adress}")
kid_ = kid1("Tej","2367 west st")
kid__ = kid2("Vivaan","2345 gogogoooo st")
kid___ = kid3("Om","6789 kagarrroo dr")
for x in (kid_,kid__,kid___):
    x.display()