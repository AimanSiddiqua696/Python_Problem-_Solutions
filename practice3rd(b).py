# WAP to check if a list contains a palindrome of elemments.(Hint:use copy() method)
list1=["m","a","a","m","p"]
# list1=["m","a","a","m"]
# list1=[1,2,3]
# list1=[1,2,1]
copy_list1 = list1.copy()
copy_list1.reverse()
if(copy_list1==list1):
    print("Palindrome")
else:
    print("Not Palindrome")