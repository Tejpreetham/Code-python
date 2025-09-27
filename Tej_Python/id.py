class studentInfo:
    def __init__(self,fname,sname, dofbday):
        self.fname = fname
        self.sname = sname
        self.dofbday = dofbday

a = studentInfo("jimmy","joan", "8/7/2010")

print(a.fname)
print(a.sname)
print(a.dofbday)

#class Person:
#  def __init__(self, name, age):
#    self.name = name
#    self.age = age
#
#p1 = Person("John", 36)

#print(p1.name)
#print(p1.age)
