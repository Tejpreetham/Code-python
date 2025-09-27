class Father:
   def __init__(self,Name,Age,siblings):
      self.Name = Name
      self.Age = Age
      self.siblings = siblings
class Son(Father):
    def __init__(self, Name,Age,siblings, adress,grade):
       super().__init__(Name,Age,siblings)
       self.adress = adress
       self.grade = grade
    def __str__(self):
        return f"{self.Name} {self.Age} {self.siblings} {self.adress} {self.grade}"
s1 = Son("Bob",11.4,11,"2345 eastwater dr",5)
print(s1)