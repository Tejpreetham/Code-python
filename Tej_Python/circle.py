class circle:
    def __init__(self,r):
        self.r = r
    def e(self):
        print(f"P = {2 * self.r * 3.14} A = {self.r * self.r * 3.14}")
c1 = circle(1)
c1.e()