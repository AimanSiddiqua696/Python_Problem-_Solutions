# *********************************************
# *********************************************
#  FILE INPUT/OUTPUT IN PYTHON (FILE HANDLING)
# *********************************************
# *********************************************
# *******************************
# EXAMPLE CODE FOR SYNTAX OF I/O
# *******************************
f=open("demo.txt","r") 
#read mode is by default if we rae not passing in the parameter of modes then r node is by default comes
# f=open("demo.txt","rt") t is used by default, no matters we are eriting it or not
data=f.read()
print(data)
print(type(data))
f.close()
# ****************
#  READING A FILE
# ****************
# *****************************
# SPECIFY NUMBER OF CHARACTERS
# *****************************
f=open("demo.txt","r") 
data=f.read(5)
print(data)
print(type(data))
f.close()
# *************************
# READ A FILE LINE BY LINE
# *************************
f=open("demo.txt","r") 
line1=f.readline()
print(line1)
line2=f.readline()
print(line2)
f.close()
# OUTPUT with space(description write in handwritten notes)
# I am learning

# Python from apna college
# PS C:\Users\User\Desktop\AimanSiddiqua\PYTHON> 
# ************************************************
# READ DATA ONLY ONE TIME AND THEN NOT PRINT THAT
# DATA AGAIN AND PRINT ONLY SPACES IN OUTPUT
# ************************************************
f=open("demo.txt","r") 
data=f.read()
print(data)
line1=f.readline()
print(line1)
line2=f.readline()
print(line2)
f.close()
# OUTPUT:
# I am learning
# Python from apna college


# PS C:\Users\User\Desktop\AimanSiddiqua\PYTHON>
# ***************************************
# SPACE AT LAST DUE TO ADDING OF EXTRA
# LINE WHICH IS NOT PRESENT IN .txt FILE
# ***************************************
f=open("demo.txt","r") 
line1=f.readline()
print(line1)
line2=f.readline()
print(line2)
line3=f.readline()
print(line3) #space comes at last due to absence of line 3 in .txt file
f.close()
# *******************
#  WRITING TO A FILE
# *******************
# WITH WRITE MODE (w)
f=open("demo.txt","w")
f.write("I want to learn javascript 123")
f.close()
# WITH APPEND MODE (a)
f=open("demo.txt","a")
f.write("Then i will move to reactJS")
f.close()
# PROCESS OF MOVE TO NEXT LINE
f=open("demo.txt","a")
f.write("\nAfter that nodejs")
f.close()
# *********************************
# GENERATION OF FILE AUTOMATICALLY
# *********************************
f=open("sample.txt","w")
f.write("Hello everyone!")
f.close()
# ***********************************
# COMBINATION OF READ AND WRITE FILE
# ***********************************
# WITH r+ MODE (replace pointer at the beginning)
f=open("sample.txt","r+")
f.write("abc")
print(f.read())
f.close()
# WITH w+ MODE
f=open("sample.txt","w+")
# f.write("abc")
print(f.read())
# if we want to get abc written in sample.txt file and in output space even in w+ mode then we do:
f.write("abc")
f.close() 
# WITH a+ MODE 
f=open("sample.txt","a+")
# f.write("abc")
print(f.read())
# if we want to get abc written in sample.txt file and in output space even in w+ mode then we do:
f.write("abz")
f.close() 
# ******************************************
# ANOTHER BETTER SYNTAX with "WITH" KEYWORD
# ******************************************
with open("demo.txt","r") as f:
    data=f.read()
    print(data)
    # f.close() is not compulsory because with keyword automatically close the file
    with open("demo.txt","w") as f:
        f.write("new data")
# ****************************
#  PROCESS OF DELETING A FILE
# ****************************
import os
os.remove("copy.txt")