# **************
# **************
#     LOOPS
# **************
# **************
# **************
# **************
#   WHILE LOOP
# **************
# **************
# *******************************
# PRINT COUNT INSIDE OF THE LOOP
# *******************************
count = 1
while count <= 5:
    print("hello")
    count += 1
#  inside the loop
    print(count)
# ********************************
# PRINT COUNT OUTSIDE OF THE LOOP
# ********************************
count = 1
while count <= 5:
    print("hello")
    count += 1
# outside loop 
print(count)   # prints 6 once after loop ends
# *************************
# PRINT ITERATOR WITH LOOP 
# *************************
i=1
while i<=5:
    print("sorry",i)
    i=i+1
print("LOOP ENDED")
# **********************************************
# PRINT REVERSE LOOP USING NUMBER/INTEGER 
# **********************************************
i=5
while i>=1:
    print("sorry",i)
    i=i-1
print("LOOP ENDED")
print("REVERSE LOOP ENDED")
# **********************************************
# PRINT ITERATOR WITH LOOP USING NUMBER/INTEGER 
# **********************************************
i=1
while i<=5:
    print(i)
    i=i+1
print("LOOP ENDED")
# **********************************************
# PRINT REVERSE LOOP USING NUMBER/INTEGER 
# **********************************************
i=5
while i>=1:
    print(i)
    i=i-1
print("REVERSE LOOP ENDED")
# *******************************
# BREAK KEYWORD FUNCTION/WORKING
# *******************************
i=1
while i<=5:
    print(i)
    if(i==3):
        break
    i=i+1
print("Loop of break keyword ended")
# **********************************
# CONTINUE KEYWORD FUNCTION/WORKING
# **********************************
i=0
while i<=5:
    if(i==3):
        i=i+1 
        continue #Skip
    print(i)
    i=i+1
print("Loop of continue keyword ended")
# PRINT ONLY ODD NUMBERS 
i=0
while i<=10:
    if(i%2==0):
        i=i+1
        continue #here skips all even numbers
    print(i)
    i=i+1
print("Loop of odd ended")
# PRINT ONLY  EVEN NUMBERS 
i=0
while i<=10:
    if(i%2!=0):
        i=i+1
        continue #here skips all odd numbers
    print(i)
    i=i+1
print("Loop of even ended")
# ****************
# ****************
#     FOR LOOP
# ****************
# ****************
#SYNTAX:
# for el(any variale) in(keyword) list:
# perform some work
# *******************
#  FOR LOOP IN LIST
# *******************
nums=[1,2,3,4,5,6]
for val in nums:
    print(val)
# ANOTHER EXAMPLE
veggies=["potatoes", "brinjal", "ladyfinger", "cucumber","onion","greenchilly",]
for val in veggies:
    print(val)
# *******************
#  FOR LOOP IN TUPLE
# *******************
tup=(1,2,3,4,5,2,6)
print(len(tup),"length")
for num in tup:
    print(num)
# ********************
#  FOR LOOP IN STRING
# ********************
str="ALGOABODE"
for char in str:
    print(char)
# ********************
#  FOR LOOP WITH ELSE 
# ********************
str="ALGOABODE"
for char in str:
    print(char)
else: #here else has no importance
    print("END")
# *******************************
# USE OF ELSE WITH BREAK KEYWORD
# *******************************
str="apnacollege"
for char in str:
    if(char=='i'):
        print("o found")
        break
    print(char)
else:
    print("END")
#******************
#  RANGE IN LOOPS
#******************
# WITHOUT LOOP
print("WITHOUT LOOP")
print(range(5))
# or
seq=range(5)
print(seq[0])
print(seq[1])
print(seq[2])
print(seq[3])
print(seq[4])
# print(seq[5]) #show error in range case
# WITH LOOP
print("WITH LOOP") #this line of code is just for heading
seq=range(10) #ended number is not included i.e.,10 is last one in this code
for i in seq:#here i stands for the numbers in sequence in range of 5
    print(i)
# or by using other syntax that is also right
for i in range(5): #range(stop)
     print(i)
# ***************************************
# THREE(3) WAYS TO WRITE RANGE FUNCTIONS
# ***************************************
# *****************
# (i). range(stop)
# *****************
print("range(stop)")
for i in range(5): #range(stop)
     print(i)
# *************************
# (ii). range(start, stop)
# *************************
print("range(start, stop)")
for i in range(2, 10): #range(start(2)(included), stop(10)(but not included))
     print(i)
# ********************************
# (iii). range(start, stop, step)
# ********************************
print("range(start, stop, step)")
for i in range(2, 10, 2): #range(start(2)(included), stop(10)(but not included), step(2)(increase by 2 steps))
     print(i)
#**************************************************
# PRINTIMG OF EVEN NUMBERS BY USING RANGE FUNCTION
#**************************************************
print("EVEN NUMBERS")
for i in range(2, 101, 2): #range(start(2)(included), stop(100)(included), step(2)(increase by 2 steps))
     print(i)
#*************************************************
# PRINTIMG OF ODD NUMBERS BY USING RANGE FUNCTION
#*************************************************
print("ODD NUMBERS")
for i in range(1, 100, 2): #range(start(2)(included), stop(100)(not included), step(2)(increase by 2 steps))
     print(i)
    #***************
    # LINEAR SEARCH
    #***************
tup=(1,4,9,16,25,36,49,64,81,100,49)
x=49
idx=0
for el in tup:
    if(el==x):
        print("Num found at idx",idx)
        break # this break is used to only print the first time coming element 
    idx=idx+1
# ***********************
#  USE OF PASS STATEMENT
# ***********************
for el in range(5):
    pass #pass statement means skip but different from continue,
# pass use where we didnot want to do any task in loop 
print("some useful work")
# USE OF PASS IN IF ELSE LOOP 
for el in range(5):
 if i>5:
    pass
print("something new") #outside of the loop
# PRACTICE QUESTIONS IN SEPARATE FILES.