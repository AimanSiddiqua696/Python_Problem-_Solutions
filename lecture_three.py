# ********************
# ********************
# (1).LISTS IN PYTHON
# ********************
# ********************
# ******************************
# LIST STORES IN DIFFERENT WAYS
#*******************************
marks=[23.4, 45.5, 83.4, 67.4, 98.5]
print(marks)
print(type(marks))
print(len(marks))
print(marks[3])
print(marks[1])
#******************************************
# MULTIPLE TYPES OF DATA CAN STORE IN LIST
#******************************************
student=["Aiman", 94.5 , 19 , "Islamabad"]
print(student)
#****************************************
# DIFF BETWEEN STRING AND LIST IN PYTHON
#****************************************
# (i) in string
str="hello" #string are immutable
print(str[0])
# str[0]="y" #TypeError: 'str' object does not support item assignment
# (ii) in list
student=["Aiman", 94.5 , 19 , "Islamabad"]
print(student[0])
student[0] = "Siddiqua"
print(student)
# ANOTHER EXAMPLE
a=["hello"]
print(a[0])
a[0]="Hello"
print(a)
#*********************************************
# ACCESS OF INDICES IN THE RANGE OF THE LIMIT
#*********************************************
# student=["Hassaan", 94.5 , 19 , "Lahore"]
# print(student[4]) #IndexError: list index out of range
# **************
#  LIST SLICING
# **************
marks=[85, 67, 78, 43, 98]
print(marks[1:4])
print(marks[1:])
print(marks[:4])
print(marks[-3:-1])
print(marks[-3:])
#************************
# LIST METHODS/FUNCTIONS
#************************
#*********************************************************
# (i) function: list.append()_Adds one element at the end
#*********************************************************
list=[2,3,1]
list.append(4) #mutating the list
print(list)
#*****************************************************
# (ii) function: list.sort()_Sortd in ascending order
#*****************************************************
# in numbers:
list=[2,3,1]
# list.sort()
print(list.sort()) # returns 'None' because it changes the original list(it has no value to return)
print(list)
# with append fuction
list=[2,3,1]
print(list.append(4)) # returns 'None' because it changes the original list(it has no value to return)
print(list.sort()) # returns 'None' because it changes the original list(it has no value to return)
print(list)#[1,2,3] bcz list has already been sorted in memory(in print(list.sort())  
# in strings:
list=["banana", "litchi", "apple"]
print(list.sort()) # returns 'None' because it changes the original list(it has no value to return)
print(list)
# in characters
list=['a', 'z', 'w', 'y', 'q', 'g', 'j', 'b', 'd', 'c', 'c']
print(list.sort())
print(list)
#*******************************************************************
# (iii) function: list.sort(reverse=True)_Sortd in descending order
#*******************************************************************
# in numbers:
list=[2,3,1]
print(list.append(4)) # returns 'None' because it changes the original list(it has no value to return)
print(list.sort(reverse=True)) # returns 'None' because it changes the original list(it has no value to return)
print(list)
# in strings:
list=["banana", "litchi", "apple"]
print(list.sort(reverse=True)) # returns 'None' because it changes the original list(it has no value to return)
print(list)
# in characters
list=['a', 'z', 'w', 'y', 'q', 'g', 'j', 'b', 'd', 'c', 'c']
print(list.sort(reverse=True))
print(list)
#*****************************************************
# (iv) function: list.reverse()_Reverses list [3,2,1]
#*****************************************************
list=['a', 'z', 'w', 'y', 'q', 'g', 'j', 'b', 'd', 'c']
list.reverse()
print(list)
#**************************************************************
# (v) function: list.insert(idx,element)_Reverses list [3,2,1]
#**************************************************************
list=[1,4,7,8]
list.insert(2, 5)#2 is index and 5 is element
print(list)
#*********************************************************************
# (vi) function: list.remove()_Removes first occurence of the element
#*********************************************************************
list=[1,4,7,4]
# list.remove(2)# ValueError: list.remove(x): x not in list
list.remove(4) # removes 1st element if it occurs two times which is at low index
print(list)
#************************************************************************
# (vii) function: list.pop(idx)_Removes element at any idx which we want
#************************************************************************
list=[1,4,7,8]
list.pop(2) #7 removes
print(list)
#********************************************************
# (viii) function: list.copy(idx)_copy the list elements
#********************************************************
list=[1,3,0,7]
list=list.copy() 
print(list)
#************************************************************************
# (ix) function: list.count()_counts the occurence of particular element
#************************************************************************
# by using springs
list=["banana", "litchi", "apple","banana", "litchi", "apple"]
print(list.count("apple"))
# by using integers
mylist=[2,4,2,4,6,2,7,8]
mylist=mylist.count(2) 
print("Number 2 appears:",mylist)
# ******************
#  IMPORTANT POINTS
# ******************
# SYNTAX OF WRITING THESE FUNCTIONS WHICH ARE SLIGHTLY DIFF FROM OTHERS BCZ 
# THEY CANNOT CHANGE THE LIST ,THEY ONLY GIVE ANSWERS
list=[1,2,3,4]
print(list.count(2))
list=[1,2,3,4]
print(list.index(2))#tells which index is present for element 4(output:2)
list=[1,2,3,4]
print(list.copy())
# *********************
# *********************
# (2).TUPLES IN PYTHON
# *********************
# *********************
tup=(1,2,4,3) #stores in parenthesis
print(type(tup))
print(tup[2])
# tup[2]=2 #TypeError: 'tuple' object does not support item assignment bcz tuples are immutable
# *************
#  EMPTY TUPLE
# *************
tup=() #empty tuple
print(tup)
print(type(tup))
# ********************************
# WRITING SINGLE ELEMENT IN TUPLE
# ********************************
tup=(1,) #comma (,) must be written with single element in tuple otherwise it assume this as integer
print(tup)
print(type(tup))
# **********************************************
# WRITTNG SINGLE ELEMENT WITHOUT COMMA IN TUPLE
# **********************************************
# (i) in integer:
tup=(1) #give answer in integer
print(tup)
print(type(tup))# class int
# (ii) in float
tup=(1.0) #give answer in float
print(tup)
print(type(tup))#class float
# (iii) in string
tup=("hello") #give answer in string
print(tup)
print(type(tup)) #class str
# ********************************************************************
# WHEN TUPLE CONTAINS MULTIPLE ELEMENTS THEN COMMA IN END IS OPTIONAL
# ********************************************************************
tup=(5,7,9,) #in multiple last comma has no fuction
print(tup)
print(type(tup))
# ******************
# SLICING IN TUPLES
# ******************
tup=(5,7,9,8) 
print(tup[1:3])
# ****************************
# METHODS/FUNCTIONS IN TUPLES
# ****************************
#*********************************************************************
# (i) function: tuple.index(element)_returns index of first occurence
#*********************************************************************
mytup=(1,2,4,7)
tup=mytup.index(4) #tells which index is present for element 4(output:2)
print(tup)
# or
tup=(1,2,4,7)
# tup.index(4)
print(tup.index(4))
#*************************************************************************
# (ii) function: tuple.count()_counts total occurence of selected element
#*************************************************************************
tup=[1,2,3,4,4,2,7,2,9,0,2]
print(tup.count(2))
# ******************
#  IMPORTANT POINTS
# ******************
# SYNTAX OF WRITING THESE FUNCTIONS WHICH ARE SLIGHTLY DIFF FROM OTHERS BCZ 
# THEY CANNOT CHANGE THE TUPLE ,THEY ONLY GIVE ANSWERS
tup=(1,2,3,4)
print(tup.count(2))
tup=(1,2,3,4)
print(tup.index(2))#tells which index is present for element 4(output:2)
tup=(1,2,3,4)
print(tup.copy())
# PRACTICE QUESTIONS IN SEPARATE FILES 