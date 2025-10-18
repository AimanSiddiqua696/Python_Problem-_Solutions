# PRINT THE ELEMENTS OF THE FOLLOWING LIST USING A LOOP 
# [1,4,9,16,25,36,49,64,81,100]
# CODE WRITING BY MY THINKING 
a=1
b=2
while a<=10:
    # c=[a**b]
    print(a**b) #using power rule
    a +=1
print("LOOP ENDED")
#**************************************
# CORRECT WAY OF WRITING LIST IN LOOPS 
#**************************************
# # CODE WRITING BY ANOTHER WAY BY SHRADHA KHAPRA
nums=[1,4,9,16,25,36,49,64,81,100]
idx=0
while idx<len(nums): #len of nums is 10
    print(nums[idx])
    idx +=1
    # ANOTHER EXAMPLE USING STRINGS BY SHARADHA KHAPRA
heroes=["ironman","thor","superman","batman"]
idx=0
while idx < len(heroes):
        print(heroes[idx])
        idx +=1


