class Sudipta:
    def __init__(self,Name):
        self.Name = Name
    def greet(self):
        print(f"Hi {self.Name}")
class Tej:
    def __init__(self,Name):
        self.Name = Name
    def greet(self):
        print(f"Hi {self.Name}")
class Shaagan:
    def __init__(self,Name):
        self.Name = Name
    def greet(self):
        print(f"Hi {self.Name}")
Sudipta_ = Sudipta("Sudipta")
Tej_ = Tej("Tej")
Shaagan_ = Shaagan("Shaagan")

for x in (Sudipta,Tej,Shaagan):
    x.greet()