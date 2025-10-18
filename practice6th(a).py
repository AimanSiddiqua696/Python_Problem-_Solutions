# AVERAGE OF 3 NUMBERS 
def average(a,b,c):
 average=(a+b+c)/3
#  or
#  sum=a+b+c
#  average=sum/3
 print(average)
 return average
average(1,2,3) #2
# WE CAN ALSO WRITE THE ABOVE FUNCTION CODE AS 
def average(a,b,c):
 average=(a+b+c)/3
#  print(average)
 return average #by skipping return in this style of coding we get None output
print(average(11,23,32)) 