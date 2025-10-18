# WAF to input a number in function and then if number is odd then print "ODD"
# and if even then print "EVEN"
def print_num():
 n=int(input("enter your number:"))
 if(n%2==0):
        print("EVEN")
 else:
        print("ODD")
        return n 
print_num()

# or

def print_num(n):
 if(n%2==0):
        print("EVEN")
 else:
        print("ODD")
        return n 
print_num(4)