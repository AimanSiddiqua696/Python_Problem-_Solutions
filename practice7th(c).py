# SERACH IF THE WORD "learning" EXISTS IN THE FILE OR NOT 
word="learning"
with open("practice.txt","r") as f:
    data=f.read()
    if(data.find(word)!=-1):
        print("Found")
    else:
        print("Not Found")
# WE CAN CHANGE INTO FUNCTION
def check_for_word():
   word="xlearning"
   with open("practice.txt","r") as f:
      data=f.read()
      if(data.find(word)!=-1):
        print("Found")
      else:
        print("Not Found")
check_for_word()