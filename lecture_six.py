# *************************
# *************************
# FUNCTIONS AND RECURSIONS 
# *************************
# *************************
# *************
#   FUNCTIONS
# *************
# *****************
# WITHOUT FUNCTION
# *****************
a=2
b=5
sum=a+b
print(sum)
# more lines of code approximately 15 to 17 lines
a=21
b=59
sum=a+b
print(sum)
# more lines of code approximately 15 to 17 lines
a=28
b=53
sum=a+b
print(sum)
# more lines of code approximately 15 to 17 lines
# ***************
# WITH FUNCTIONS
# ***************
#function definition
def calc_sum(a,b):#a,b are parameters
 sum=a+b
 print(sum)
 return sum
calc_sum(2,5) #function calling;2,5 are arguments
calc_sum(21,59)
calc_sum(28,53)
# ANOTHER EXAMPLE WITH DIFFERENT STYLE OF CODING
def calc_sum(a,s):
 return a+s
sum=calc_sum(1029,2738)
print(sum)
# ANOTHER EXAMPLE WITHOUT WRITING ANYTHING IN THE PARENTHESIS AND WITHOUT RETURN
def print_hello():
 print("hello")
print_hello()
print_hello()
print_hello()
print_hello()
print_hello()
# ANOTHER STYLE OF WRITINNG FUNCTIONS 
def sum(a,b):
 s=a+b
 return s
print(sum(2,3))
# None IN OUTPUT BECAUSE ABSENCE OF RETURN 
def print_hello():
 print("hi")
output=print_hello()
print(output) #None
# *********************
# AVERAGE OF 3 NUMBERS 
# *********************
def average(a,b,c):
 average=(a+b+c)/3
#  or
#  sum=a+b+c
#  average=sum/3
 print(average)
 return average
average(1,2,3) #2
# WE CAN ALSO WRITE THE ABOVE FUNCTION CODE AS 
def average(a,b,c):
 average=(a+b+c)/3
#  print(average)
 return average #by skipping return in this style of coding we get None output
print(average(11,23,32))
# *****************************
# TYPES OF FUNCTIONS IN PYTHON 
# *****************************
# **********************
# (I) BUILT_IN FUNCTION
# **********************
# *********************
# (i) PRINT() FUNCTION
# *********************
print("apnacollege","sharadhakhapra") #sep=" "(separater is used for separation(space) and it is builtin function)
print("apnacollege")
print("aimansiddiqua") #end="/n"-> used of printing in next line
print("apnacollege",end="$") #by writing end=" ", we get apnacollege and algoabode on the same line by $ sign between both strings
print("codewithharry",end=" ") #by writing end=" ", we get apnacollege and algoabode on the same line
print("Algoabode")
# *********************
# (ii) LEN() FUNCTION 
# *********************
str="apnacollege"
print(len(str))
# **********************
# (iii) TYPE() FUNCTION
# **********************
str="apnacollege"
print(type(str))
# **********************
# (iv) RANGE() FUNCTION
# **********************
# range=(1,6,2)
for el in range(1,6,2):
 print(el) 
#  or
seq=range(5) #ended number is not included i.e.,10 is last one in this code
for i in seq:#here i stands for the numbers in sequence in range of 5
    print(i)
#*****************************
# (II) USER DEFINED FUNCTIONS 
#*****************************
# already written by programmers
# ********************
#  DEFAULT PARAMETERS
# ********************
print("default parameter")
def cal_prod(a,b=2):
 print(a*b)
 return a*b
cal_prod(4)
# or
def cal_prod(a=3,b=2):
 print(a*b)
 return a*b
cal_prod()
# ***********
#  RECURSION
# ***********
# recursive function
print("recursive function")
def show(n):
  if(n==0):#if we are not writing this if condition and return then we get these below two lines in output
   return
   #[Previous line repeated 996 more times]
# RecursionError: maximum recursion depth exceeded
  print(n)
  show(n-1) # Again calling
  print("END")
show(3)
# ANOTHER EXAMPLE
def show(n):
 if(n==-1): #base case
  return
 print(n)
 show(n-1)
 print("helloworld")
show(5)
# FACTORIALL OF n NUMBER 
def fact(n):
 if(n==0 or n==1):
  return 1
 return fact(n-1) * n #fact with n-1 is so important for getting factorial correct answer
print(fact(4))
 