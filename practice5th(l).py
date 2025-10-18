# WAP to find the factorial of first n numbers.(using for) 
n=5
Factorial=1
i=1
while i<=n:
    Factorial *=i
    i +=1
print("total Factorial:",Factorial)
# USING FOR LOOP 
n=5
fact=1

for i in range(1,n+1): # n+1=6
    fact=fact *i
    # value of factorial updat after each iteration
print("Total factorial:",fact)