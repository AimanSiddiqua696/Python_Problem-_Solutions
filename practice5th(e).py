# SEARCH FOR A NUMBER X IN THIS TUPLE USING LOOP 
# [1,4,9,16,25,36,49,64,81,100]
# a=int(input("enter your number:"))
nums=(1,4,9,16,25,36,49,64,81,100,36)
X=36
idx=0 #initialization
while idx<len(nums):
 if(nums[idx]==X):
  print("Found at idx",idx)
#   break #reserved keyword which terminate the loop
 
 else:
  print("Finding...")

 idx +=1