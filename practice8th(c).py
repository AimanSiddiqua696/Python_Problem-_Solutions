# ADDITION AND SUBTRACTION OF COMPLEX NUMBERS 
class Complex:
    def __init__(self,real,img):
        self.real=real
        self.img=img
    def shownumber(self):
        print(self.real,"i", self.img,"j")
    # def __add__(self,num2):
    # or 
    def add(self,num2):
        newreal=self.real+num2.real
        newimg=self.img+num2.img
        return Complex(newreal,newimg)
    def sub(self,num2):
        # def __sub__(self,num2):
        newreal=self.real-num2.real
        newimg=self.img-num2.img
        return Complex(newreal,newimg)
num1=Complex(1,3)
num1.shownumber()
# print(num1.real,num1.img)
num2=Complex(4,9)
num2.shownumber()
num3=num1.add(num2)
num3=num1.sub(num2)
# or
# num3=num1 + num2
# num3=num1 - num2
num3.shownumber()
