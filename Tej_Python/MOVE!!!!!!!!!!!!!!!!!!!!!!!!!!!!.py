class car:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def move(self):
        print(f"Move {self.brand} {self.model}!")

        
class ship:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def move(self):
        print(f"Sail {self.brand} {self.model}!")
        
class Plane:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model

    def move(self):
        print(f"Fly {self.brand} {self.model}!")

c1 = car("Nissan","Rogue" )
s1 = ship("Ibiza","Touring 35")
p1 = Plane("Boeing", 737)

for x in (c1,s1,p1):
    x.move()