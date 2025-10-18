# WAF to convert USD to PKR 
def cal_con(n):
    for i in range(1,n+1):
        i=i*282
    print(i)
cal_con(2)
# CODE WITHOUT LOOP 
def converter(usd_val):
    pkr_val=usd_val*281.9
    print(usd_val,"USD=", pkr_val,"PKR")
converter(100)








# def cal_fact(n):
#  fact=1
#  for item in range(1,n+1):
#         fact *=item
#  print(fact)
# cal_fact(6)