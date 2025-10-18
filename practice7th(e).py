# FORM A FILE CONTAINING NUMBERS SEPARATED BY COMMA, PRINT THE COUUNT OF EVEN NUMBERS 
# Steps 
# (i) individual numbers
# (ii) casting into int
with open("practice1.txt","r") as f:
    data=f.read()
    print(data)
    # f.close()
    num=""
    for i in range(len(data)):
        if(data[i]==","):
            print(int(num))
            num=""
        else:
            num +=data[i]

# ANOTHER THE BEST METHOD

# BY USING SPLIT METHOD WE GET NUMBERS IN LIST
count=0
with open("practice1.txt","r") as f:
    data=f.read()
    nums=data.split(",")
    print(nums)
# comma is used as separater and we extract our strings
# now we  type cast our individual string(e.g., 68,etc) into int 
for val in nums:
    if(int(val)%2==0):
        count +=1
print(count)