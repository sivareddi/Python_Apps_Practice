class Calculator:
    num = 100
    def __init__(self, a, b):
        self.firstNumber = a
        self.secondNumber = b
        print("I am the constructor for Calculator class and "
              "called automatically when object is created for this class")
    def getdata(self):
        print("I am now executing as a method in class")
    def add(self):
        self.num = self.firstNumber + self.secondNumber
        return self.num
    def square(self):
        self.num = self.firstNumber * self.firstNumber
        return self.num

calc = Calculator(101,20)
calc.getdata()
print(calc.num)
print(calc.add())
print(calc.square())
