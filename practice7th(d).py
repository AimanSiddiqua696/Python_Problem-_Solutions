# WAF TO FIND IN WHICH LINE OF THE FILE DOES THE WORD "LEARNING OCCUR FIRST."
# "PRINT -1 IF WORD NOT FOUND"
def check_for_word():
    word="learning"
    data=True
    line_no=1
    with open("practice.txt","r") as f:
        while data:
            data=f.readline()
            if(word in data):
             print(line_no)
             return
            line_no +=1

    return -1 # to get -1 in output when we enter wrong word that is not present in .txt file
# so for this we wrtie print(check_for_line())
# check_for_word() #we get nothing if wrong word enter
print(check_for_word()) #-1 or None will come
