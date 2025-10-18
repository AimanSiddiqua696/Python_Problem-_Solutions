# WAF to find the factorial of n.(n is the parameter)
def cal_fact(n):
 fact=1
 for item in range(1,n+1):
        fact *=item
 print(fact)
cal_fact(6)