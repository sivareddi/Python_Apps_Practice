from classInPython import Calculator
class ChildImpl(Calculator):
    num2 = 200
    def __init__(self):
        Calculator.__init__(self, 2, 10)

    def getcompletedata(self):
        return f"{self.firstNumber}, {self.secondNumber}, {self.num}, {self.num2}"

childObj = ChildImpl()
print(childObj.getcompletedata())
