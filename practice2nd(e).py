# WAP to find the greatest of 4 numbers entered by the user
a=int(input("Enter first number:"))
b=int(input("Enter second number:"))
c=int(input("Enter third number:"))
d=int(input("Enter fourth number:"))
if(a>=b and a>=c and a>=d):
    print("First number is the largest:",a)
elif(b>=c and b>=d):
    print("Second number is the largest:",b)
elif(c>=d):
    print("Third number is the largest:",c)
else:
    print("Fourth number is the largest:",d)
    
# if(a>=b and a>=c and a>=d):
#     print(a)
# elif(b>=a and b>=c and b<=d):
#     print(b)
# elif(c>=a and c>=b and c<=d):
#     print(c)
# else:
#     print(d)