
class mat:
    def __init__(self,a):
        self.a=a
    def __add__(self,other):
        return self.a*other.a
o1=mat(10)
o2=mat(20)
print(o1+o2)
