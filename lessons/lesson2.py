class Parent:
    def __init__(self, height, weight):
        self.height = height
        self.weight = weight

    def Imt(self):
        print(self.height/self.weight)

class My:
    def main(self):
        self.height = int(input('Ur height: '))
        self.weight = int(input('Ur weight: '))

        if self.weight == 0:
            print("salam alleykum")
        else:
            print(self.height/self.weight)
            print(self.height - self.weight)


class Child(Parent, My):
    def minus(self):
        print(self.height - self.weight)

uwu = Child(150, 41)
uwu.Imt()
uwu.minus()
uwu.main()

