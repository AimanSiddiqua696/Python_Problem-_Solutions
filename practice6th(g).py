# WRITE A RECURSIVE FUNCTION TO CALCULATE THE SUM OF FIRST n NATURAL NUMBERS 
def sum(n):
 if(n==0):
  return 0
#  print(n)
 return sum(n-1)+n
sum=sum(5)
print(sum)
