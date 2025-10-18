# WAP to find the greatest of 3 numbers entered by the user
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
if(a>=b and a>=c):
    print(a)
elif(b>=a and b>=c):
    print(b)
elif(c>=a and c>=b):
    print(c)
#    OR
#     print("First number is largest:",a)
# elif(b>=c):
#     print("Second number is largest:",b)
# else:
#     print("Third number is largest:",c)

