# WAF THAT REPLACE ALL OCCURENCES OF JAVA WITH PYTHON IN ABOVE FILE 
# with open("practice.txt","w") as f:
#     f.write("Hi everyone\nwe are learning file I/O")
#     f.write("\nusing python\nI like programming in python")
    # ANOTHER PROPER METHOD 
    # first we read the data and then overwrite that data
with open("practice.txt","r") as f:
    data=f.read()
    # data is a string so that's why we can use string's method which is replace method/function
    new_data=data.replace("java","python")
    print(new_data)
    # now we overwrite this above data
with open("practice.txt","w") as f:
    f.write(new_data)
    
