# WAP to find the sum of first n(natural numbers) numbers(means sum of 1 to 5=15).(using while) 

# USING WHILE LOOP 
# by my logic 
n=1
sum=0
while n<=5:
    sum +=n
    n+=1
print("TotalSum:",sum)
# by shradha mam logic 
n=7
sum=0
i=1
while i<=n:
    sum +=i
    i +=1
print("total sum:",sum)

# USING FOR LOOP BY SHARADHA MA'AM

n=5 #first five numbers(1 to 5)
sum=0
for i in range(1,n+1): #here from (1,n+1) 1 is start means we should  start from 1
    sum +=i
print("total sum =",sum)
