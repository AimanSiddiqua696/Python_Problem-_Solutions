# *************************
# *************************
#     1. S T R I N G S
# *************************
# *************************
str1="This is a string."
str2='Aiman Siddiqua'
str3="""This is also a string"""
# why we use duoble course and single course
# 'this is apnacollege's tutorial'(wrong)
# 'this is apnacollege"s tutorial'(correct)
# or
# "this is apnacollege's tutorial"(correct)
# **************************************
# FUNCTION OF ESCAPE SEQUENCE CHARACTER
# **************************************
str4 = "This is a string.\nwe are creating it in python"
print(str4)
# ********************************************
# FUNCTION OF TAB ESCAPE SEQUENCE CHARACTER\t
# ********************************************
str5 = "This is a string.\twe are creating it in python"
print(str5)
# **************
# CONCATENATION
# **************
str1="Aiman"
str2="Siddiqua"
print(str1+str2)
# or
final_str=str1+str2
print(final_str)
# *********************
# LENGTH OF THE STRING
# *********************
str1="pakistan" #its length is 8 because it has 8 characters
len1=len(str1)
print(len1)
str2="Zindabaad"#its length is 9 because it has 9 characters
len2=len(str2)
print(len2)
final_str=str1+ " " + str2
print(final_str)
print(len(final_str))
# ***********
# INDEXING
# ***********
str="apna_college"
ch=str[4]
print(ch)
# ***********
#* SLICING *
# ***********
str="Aiman_Siddiqua"
print(str[0:5]) #Aiman
print(str[5:len(str)]) #_Siddiqua
print(str[1:4]) #ima
print(str[6:12]) #Siddiq
print(str[7:15]) #iddiqua
print(str[7:18]) #iddiqua (same result)
print(str[:4]) #[0:4]
print(str[0:]) #[5:len(str)]
# ****************************
# SLICING WITH NEGATIVE INDEX
# ****************************
str="Apple"
print(str[-3:-1]) #pl
print(str[-5:-1]) #appl
# ****************
# STRING FUNCTIONS
# ****************
# ***********************************************************************
# (i) function: str.capitalize()_Capitalizes first letter of the string
# ***********************************************************************
str="i am a girl"
print(str.capitalize()) #I am a girl
print(str) # i am a girl bcz capitalize function  works only 1 time 
print("success comes with consistency".capitalize())
str="my name is Aiman Siddiqua"
str=str.capitalize()
print(str)
# *****************************************************************
# (ii) function: str.replace(old,new)_Replaces part of the string
# *****************************************************************
str="I love programming"
print(str.replace("programming","python"))
str="I am studing python from apna college"
print(str.replace("o", "a"))
# *********************************************************************
# (iii) function: str.find(word)_Finds the index of the first occurence
# *********************************************************************
str="it is raining cats and dogs"
print(str.find("cats")) #14
str="it is raining cats and dogs"
print(str.find("a"))
str="it is raining cats and dogs"
print(str.find("A")) #-1( bcz -1 is not a valid index it is only use in slicing concept)
# ***************************************************************************************
# (iv) function: str.count(word)_Counts the occurence how many times a substring appears
# ***************************************************************************************
str="work hard, work smart"
print(str.count("work"))
str="I am studing python from apna college"
print(str.count("o")) #3
# ****************************************************************
# (v) function: str.upper()_Converts all characters to uppercase
# ****************************************************************
str="success is yours"
print(str.upper())
str="hello world"
print(str.upper())
# ****************************************************************
# (vi) function: str.lower()_Converts all characters to lowercase
# ****************************************************************
str="VICTORY IS NEAR"
print(str.lower())
str="HELLO WORLD"
print(str.lower())
# *********************************************************************
# (vii) function: str.title()_Capitalize the first letter of each word
# *********************************************************************
print("never give up".title()) #this style writing code is adopted by chatgpt
print("hard work pays off".title())
# **********************************************************************************
# (viii) function: str.startswith(prefix)_Checks if string starts with a given word
# **********************************************************************************
str="Hard work brings success"
print(str.startswith("Hard")) #True
str="Never stop learning"
print(str.startswith("stop")) #False
# ********************************************************************
# (ix) function: str.endswith("")_Check if string ends with given word
# ********************************************************************
str="I am studing python from apna college"
print(str.endswith("college")) #True
str="I am studing web development from code with harry"
print(str.endswith("apple")) #False
# *******************************************************
# (x) function: str.split()_splits a string into a list
# *******************************************************
str="Success needs discipline"
print(str.split())
print("Pray and work hard".split())
# **********************************************************************
# (xi) function: str.join()_Joins a list into a string with a separator
# **********************************************************************
words=["Never", "Give", "Up"]
print(" ".join(words))
lines=["Hard", "work", "Pays", "Off", ]
print("-".join(lines))
# ****************************
# ****************************
#  2. C O N D I T I O N A L S
# ****************************
# ****************************
# ***********************
# CONDITIONAL STATEMENTS:
# ***********************
age=19
# if(True):
if(age>= 18):
    print("can vote")
    print("can drive")
    # ANOTHER EXAMPLE
light="green"
if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yello"):
    print("look")
print("End of the code")
  # ANOTHER EXAMPLE
num = 5
if(num > 2):
    print("Greater than 2")
if(num > 3):
    print("Greater than 3")
 # ANOTHER EXAMPLE(WHEN ELIF NOT WORKS)
num = 9
if(num > 5):
    print("Greater than 5")
elif(num > 3):
    print("Greater than 3")
      # ANOTHER EXAMPLE with else statement
light="pink"
if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go")
elif(light == "yello"):
    print("look")
else:
    print("Light is broken")
print("End of the code")
    # ANOTHER EXAMPLE with if else
age=11
if(age>= 18):
    print("can vote")
else:
    print("CANNOT  vote")
# ******************************************************************* 
    # STUDENTS GRADES BASED ON MARKS BY USING CONDITIONAL STATEMENTS
# *******************************************************************
marks=74
if(marks>=90):
   grade="A"
elif(marks>=80 and marks<90):
   grade="B"
elif(marks>=70 and marks<80):
   grade="C"
else:
    grade="D"
print("grade of the student ->",grade)
# if we get marks as input from the user then
marks=int(input("Enter the marks of the student:"))
if(marks>=90):
   grade="A"
elif(marks>=80 and marks<90):
   grade="B"
elif(marks>=70 and marks<80):
   grade="C"
else:
    grade="D"
print("grade of the student ->",grade)
# **********
#  NESTING
# **********
age=34
if(age>=18):
    if(age>=85):
        print("cannot drive")#if we write age>=85 the this statement execute in output
    else:
     print("can drive")
else:
    print("also cannot drive")
    # PRACTICE QUESTIONS ARE IN SEPARATE FILES 