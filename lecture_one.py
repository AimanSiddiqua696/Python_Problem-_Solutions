# SYNTAX
print("Hello World")
# WRITING STYLE OF STRING,INTEGER, AND FLOAT
print("Aiman Siddiqua")
print("My name is Aiman Siddiqua.","my age is 19.")
print(34)
print(56)
print(20+32)
# MEMORY
name="Aiman"
age=19
price=25.99
print(name)
print(age)
print(price)
print("my name is:", name)
print("my age is :", age)
age=20
age2=age
print("my age is:",age)
# DATATYPE IN OUTPUT
 # here type is actually a short word for datatype
print(type(name)) 
print(type(age))
print(type(price))
# WRITING STRING IN DIFFERENT TYPES OF COMMAS
name="Aiman"
name="'Aiman'"
name='Aiman'
print(name)
print(name)
print(name)
# WRITING BOOLEAN DATATYPE EXPRESSION SYNTAX
old=True
print(type(old))
# WRITING NONE DATATYPE SYNTAX
a=None
print(type(a))
# PRINT SUM
a=200
b=546
sum=a+b
print(sum)
# PRINT DIFF(DIFFERENCE)
a=30
b=56
diff=a-b
print(diff)
# COMMENTS IN PYTHON
# (1) SINGLE LINE: 
print("hello world")
# print("hello world")
#(2) MULTILINE COMMENTS:
"""
I am a comment.
hello friends .
what's going on?
"""
# ARITHMETIC OPERATORS
a=5
b=2
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)  #Modulus operator: in this remainder is 
print(a**b) #Power operator a^b
# RELATIONAL OPERATORS
a=50
b=20
print(a == b) #False
print(a != b) #true
print(a >= b) #true
print(a > b) #true
print(a < b) #False
print(a <= b) #False
# ASSIGNMENT OPERATOR
num=10
# num=num + 10
# or
# num += 10
# num -= 10
# num *=5
# num /= 5
# num %= 5
num **=5
# print(num)
# or
print("num:",num) #50,2
# LOGICAL OPERATORS
# 1. NOT OPERATOR
print(not False)
print(not True)
a=50
b=30
print(not(a>b)) #false(true)=false
# 2. AND OPERATOR
# True True= True
# True False= False
# False True= False
# False False= False
val1 = True
val2 = False
print("AND operator",val1 and val2)
# 3. OR OPERATOR
# True True= True
# True False=True
# False True= True
# False False= False
print("OR operator",val1 or val2)
print("OR operator",(a==b) or (a>b))
# TYPE CONVERSION
a=2
b=4.25
sum=a+b #2.0+4.25= 6.25
print(sum)
print(type(a))
# a="5"
# b=4.67
# print(a+b) error will come beacuse string is not add
# in the floating value in python
# TYPE CASTING
a=float("2")
# a=float("Aiman") it shows an error because this type 
# of string is not convert into float beause Aiman is name
b=4.25
print(type(a))
print(a+b)
# TYPE CASTING IN STRING
a=3.13
a=str(a)
print(type(a))
# INPUT IN PYTHON
input("enter your name: ")
# or
name=input("enter your name: ")
print("Welcome ",  name)
name=input("enter your age: ")
print("Welcome ",  name)
val=input("enter some value: ")
print(type(val), val) #"25", "99.99"
# CONVERT INPUT FROM STRING DATATYPE TO INT AND FLOAT
val=int(input("enter some value: "))
print(type(val), val) #"25", "99.99"
# LET SUPPOSE NOW WE PRINT OUR NAME AGE AND MARKS
name=input("Enter your name:")
age=int(input("Enter your age:"))
marks=float(input("Enter your mrks:"))
print("Welcome", name)
print("age", age)
print("marks",marks)
# PRACTICE QUESTIONS IN SEPARATE FILES