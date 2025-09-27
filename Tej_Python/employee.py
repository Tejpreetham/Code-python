class employee:
    def __init__(self, fname, sname, phonenum, regnum, nonvegornot):
        self.fname = fname
        self.sname = sname
        self.phonenum = phonenum
        self.regnum = regnum
        self.nonvegornot = nonvegornot

    def __str__(self):
        return f"{self.fname} {self.sname} {self.phonenum} {self.regnum} {self.nonvegornot}"

    def sen(self):
        print("Is my info correct?")

info = employee("Billy","Bob",2434567395,45.67,False) 
print(info)
info.sen()