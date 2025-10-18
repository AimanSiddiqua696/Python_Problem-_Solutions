# WAP a program to enter marks of three subjects from the user and store them in a 
# dictionary start with an empty dictionary and add on by one.use subject name as key 
# and amrks as value.
a=int(input("Enter marks of first subject:"))
b=int(input("Enter marks of second subject:"))
c=int(input("Enter marks of third subject:"))
# dict={a,b,c}
# print(dict)
null_dict={}
null_dict["english"]=a
null_dict["science"]=b
null_dict["mathematics"]=c
print(null_dict)
# *****
# *****
#  OR
# *****
# *****
mark1=int(input("Enter marks of first subject:"))
mark2=int(input("Enter marks of second subject:"))
mark3=int(input("Enter marks of third subject:"))
dict={mark1,mark2,mark3}
print(dict)
null_dict={}
null_dict["english"]=mark1
null_dict["science"]=mark2
null_dict["mathematics"]=mark3
print(null_dict)
# *********************************
# *********************************
# or by using methodname.update
# *********************************
# *********************************
marks={}
X=int(input("enter phy:"))
marks.update({"phy":X})

Y=int(input("enter phy:"))
marks.update({"math":Y})

Z=int(input("enter phy:"))
marks.update({"chem":Z})
print(marks)
