#1
class Kvadrat:
    @staticmethod
    def maydon(a):
        return a * a
print(Kvadrat.maydon(5))
#3
class Yuza:
    qiymat=10
    @staticmethod
    def kvadrat(a):
        return a * a
    @classmethod
    def sa1(cls):
        return cls.qiymat
print(Yuza.kvadrat(5))
print(Yuza.sa1())
#4
class Talaba:
    def __init__(self,ism,yosh):
        self.ism=ism
        self.yosh=yosh
    def format(self):
        return f'Talabaning ismi:{self.ism}, yoshi:{self.yosh}.'
talaba1=Talaba("Saidansaf",11)
print(talaba1.ism,talaba1.yosh)
#5
class Kopaytma:
    @staticmethod
    def son(a,b):
        return a*b
print(Kopaytma.son(5354,964))