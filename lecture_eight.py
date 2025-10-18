# *******
# *******
#  OOPS
# *******
# *******
class Student:
    name="karan"
s1=Student()
print(s1.name)
s2=Student()
print(s2.name)
# ****************
# ANOTHER EXAMPLE 
# ****************
class Car:
    color="blue"
    brand="mercedes"
car1=Car()
print(car1.color)
print(car1.brand)  
# *************************************
# USE OF --init-- FUNCTION/CONSTRUCTOR 
# *************************************
class Student:
    def __init__(self): #<__main__.Student object at 0x0000027c4a0d9bb0>
     print(self)
     print("adding new student in database..")
s1=Student()
print(s1) #<__main__.Student object at 0x0000027c4a0d9bb0>
# self and s1 has same output.means in definition it is self and in calling it is s1.but both have same meaning
# **********************************
# ADDING MORE PARAMETERS WITHS SELF 
# **********************************
class Student:
   def __init__(self, fullname):
      self.name=fullname
      print("Adding new student n database..")
s1=Student("Aiman")
print(s1.name) #Aiman
# ********************************************************
# ANOTHER EXAMPLE WITH SAME PARAMETER AND  LOCAL VARIABLE 
# ********************************************************
class Student:
 def __init__(self,name,marks):
   self.name=name
   self.marks=marks
   print("Adding new student in database..")
s1=Student("karan",98)
print(s1.name,s1.marks)
s2=Student("arjun",88)
print(s2.name,s2.marks)
# ***************************
# CATEGORIES OF CONSTRUCTORS 
# ***************************
# *************************
# (i).default constructors 
# *************************
class Student:
 def __init__(self):#constructor
   pass
# ********************************
# (ii).PARAMETERIZED CONSTRUCTORS 
# ********************************
class Student:
 def __init__(self,name,marks):
   self.name=name
   self.marks=marks
   print("Adding new student in database..")
s1=Student("aiman",98)
print(s1.name,s1.marks)
s2=Student("siddiqua",99)
print(s2.name,s2.marks)
# *********************************************************
# OBJECT WITHOUT self. AND STORE THAT OBJECT ONLY ONE TIME 
# IN MEMORY SPACE AND WRITE THAT BEFORE INIT FUNCTION
# *********************************************************
class Student:
  college_name="ABC College" #class attribute
  name="anonymous"
  def __init__(self,name,marks):
   self.name=name #object attribute
   self.marks=marks
   print("Adding new student in database..")
s1=Student("aiman",98)
print(s1.name,s1.marks)
s2=Student("siddiqua",99)
print(s2.name,s2.marks)
print(s2.college_name)
# or we can write it in the form of class.attribute
print(Student.college_name) #class.attribute
print(Student.name) #class.attribute
# *******
# METHOD 
# *******
class Student:
 def __init__(self,name,marks): #constructor definition
   self.name=name
   self.marks=marks
 def welcome(self):#method definition
   print("Welcome Students")
  #  or by using self we can access properties of self 
   print("Welcome Student",self.name)
 def get_marks(self):
  #  print(self.marks)
   return self.marks
s1=Student("karan",97)#creating object 
s1.welcome()
print(s1.get_marks())
# ***************
# STATIC METHODS
# ***************
class Student:
 @staticmethod # Convert a function to be a static method.
 def hello():
   print("hello")
  #  calling the static method without creating an object
Student.hello()
# ************
# ************
# ABSTRACTION 
# ************
# ************
class Car:
  def __init__(self):
    self.clutch=False
    self.acc=False
    self.brk=False
  def start(self):
    self.clutch=True
    self.acc=True
    self.brk=True
    print("car started")
s1=Car()
s1.start()
# **************
# **************
# ENCAPSULATION 
# **************
# **************
# all above codes where we are making class and in that class we put attributes and also methods,
# encapsulation is done
# ************
# DEL KEYWORD 
# ************
class Student:
    def __init__(self,name):
        self.name=name
s1=Student("Aiman")
print(s1.name)
# output:
# Aiman
# del s1.name #we comment out this line because if we not comment it then our further code will not learn
print(s1.name) # give error because name was deleted in the above line
# output:
# AttributeError: 'Student' object has no attribute 'name'
# ************************************
# PUBLIC(LIKE) ATTRIBUTES AND METHODS 
# ************************************
class Account:
    def __init__(self,acc_no,acc_pass):
        self.account_num=acc_no
        self.account_pass=acc_pass
acc1=Account(12345,"abcde")
print(acc1.account_num)
print(acc1.account_pass)
# **************************************
# Private (LIKE) ATTRIBUTES AND METHODS 
# **************************************
class Account:
    def __init__(self,acc_no,acc_pass):
        self.account_num=acc_no
        self.__account_pass=acc_pass
    def reset_pass(self):
        print(self.__account_pass) #print password because it is in the class 
acc1=Account(12345,"abcde")
print(acc1.account_num)
print(acc1.reset_pass())
# print(acc1.__account_pass)# AttributeError: 'Account' object has no attribute '__account_pass'
# bcz outside the class
# ********************************
# CONCEPTUALLY PRIVATE THE THINGS 
# ********************************
class Person:
    __name="anonymous"
    def __hello(self):
        print("hello person!")
    def welcome(self):
        self.__hello()
p1=Person()
print(p1.welcome())
# ************
# ************
# INHERITANCE 
# ************
# ************
class Car:
    color="blue"
    @staticmethod
    def start():
        print("car started..")
    @staticmethod
    def stop():
        print("car stopped.")
class ToyotaCar(Car):
    def __init__(self,name):
        self.name=name
car1=ToyotaCar("fortuner")
car2=ToyotaCar("prius")
print(car1.name)
print(car2.name)
print(car1.start())
print(car1.stop())
print(car1.color)
# **********************
#  TYPES OF INHERITANCE
# **********************
# ***********************
# (i).SINGLE INHERITANCE 
# ***********************
class Car:
    color="blue"
    @staticmethod
    def start():
        print("car started..")
    @staticmethod
    def stop():
        print("car stopped.")
class ToyotaCar(Car):
    def __init__(self,name):
        self.name=name
car1=ToyotaCar("fortuner")
car2=ToyotaCar("prius")
print(car1.name)
print(car2.name)
print(car1.start())
print(car1.stop()) #with function/method none will also come in output
print(car1.color)
# *****************************
# (ii).MULTI_LEVEL INHERITANCE 
# *****************************
class Car:
    @staticmethod
    def start():
     print("car started..")
    @staticmethod
    def stop():
        print("car stopped.")
class ToyotoCar(Car):
    def __init__(self,brand):
        self.brand=brand
class Fortuner(ToyotoCar):
    def __init__(self,type):
    # def __init__(self,type,brand):
        self.type=type
        # super().__init__(brand)
car1=Fortuner("diesel")
# car1=Fortuner("diesel","prius")
print(car1.type)
car1.start()
car2=ToyotoCar("corollar")
print(car2.brand) 
# print(car1.brand)

# ***************************
# (iii).MULTIPLE INHERITANCE 
# ***************************
class A:
    var1="Welcome to class A"
class B:
    var2="Welcome to class B"
class C(A,B):
    var3="Welcome to class C"
c1=C()
print(c1.var3)
print(c1.var2)
print(c1.var1)
# ****************************
# SUPER METHOD IN INHERITANCE
# ****************************
class Car:
    def __init__(self,type):
        self.type=type
    @staticmethod
    def start():
        print("car started..")
    @staticmethod
    def stop():
        print("car stopped.")
class ToyotaCar(Car):
    def __init__(self,name,type):
        super().__init__(type) # accessed the properties of parent class and
        # actually we call our constructer of parent class 
        self.name=name
        # way to call any method of our parent class 
        super().start()
car1=ToyotaCar("prius","electrical")
print(car1.name)
print(car1.type)
# **************************************************
# CALLING OF CLASS ATTRIBUTE AND INSTANCE ATTRIBUTE 
# **************************************************
class Person:
    name="anonymous"
    def changeName(self,name):
        self.name=name
p1=Person()
p1.changeName("Aiman Siddiqua")
print(p1.name) #Print instance attribute
print(Person.name) #Print class attribute
# **********************************************
# CHANGING OF CLASS ATTRIBUTE BY DIFFERENT WAYS
# **********************************************
# (i)
class Person:
    name="anonymous"
    def changeName(self,name):
        Person.name=name
p1=Person()
p1.changeName("Aiman Siddiqua")
print(p1.name) 
print(Person.name) 
# (ii)
class Person:
    name="anonymous"
    def changeName(self,name):
        self.__class__.name="Rahul Kumar"
p1=Person()
p1.changeName("Aiman Siddiqua")
print(p1.name) 
print(Person.name) 
# *************
# CLASS METHOD
# *************
class Person:
    name="anonymous"
    @classmethod
    def changeName(cls,name):
        cls.name=name
p1=Person()
p1.changeName("Mahpeker")
print(p1.name) 
print(Person.name) 
# **********
#  PROPERTY
# **********
class Student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math
        # self.percentage=(self.phy+self.chem+self.math)/3
    # def calcpercentage(self): #this function use to change %age when marks are change
    #     self.percentage=str((self.phy+self.chem+self.math)/3)+"%"
    @property #gives latest calculated result
    def percentage(self):
        return str((self.phy+self.chem+self.math)/3)+"%"

stu1=Student(99,98,95)
print(stu1.percentage)
stu1.phy=89
# print(stu1.phy)
print(stu1.percentage) #use when property decorator is use
# stu1.calcpercentage()
# print(stu1.percentage)
# ************************************
# ************************************
# POLYMORPHISM (OPERATOR OVERLOADING)
# ************************************
# ************************************
# IMPLICIT OVERLOADING ALREADY PYTHON DESIGNED 
print(1+2) #3
print(type(1))
print("algo"+"abode")#concatenate
print(type("algo"))
print([1,2,3]+[4,5,6])#merge
print(type([1,2,3]))
# OVERLOADING IN OUR OWN CLASSES
# ADDING OFCOMPLEX NUMBER EXAMPLE 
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