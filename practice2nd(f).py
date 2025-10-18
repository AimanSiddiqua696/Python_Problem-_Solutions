# WAP to check if a number is a multiple of 7 or not
num=int(input("Enter your number:"))
rem=num%7
if(rem==0):
    print("YES, this number is a multiple of 7")
else:
    print("NO")