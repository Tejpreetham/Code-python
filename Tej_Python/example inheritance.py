class human:
    def __init__(self, sname, bloodgroup):
     self.sname = sname
     self.bloodgroup = bloodgroup

class person(human):
   def __init__(self,sname,bloodgroup,name,dofb,age):
      super().__init__( sname, bloodgroup)
      self.name = name
      self.dofb = dofb
      self.age = age 

   def __str__(self):
      return f"{self.sname} {self.bloodgroup} {self.name} {self.dofb} {self.age}"
      
p1 = person("Bob","O+","Billy","2/3/2001",24)
print(p1)