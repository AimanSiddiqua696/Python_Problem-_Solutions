# WRITE A RECURSIVE FUNCTION TO PRINT ALL ELEMENTS IN A LIST. 
# HINT:use list and index as parameters 

cities=["islamabad","karachi","quetta","lahore","peshawar","baltistan"]

def print_list(list,idx):
   
     if(idx==len(list)): #  if(idx==len(list)-1):
        return
     print(list[idx])
     print_list(list,idx+1) #here basically we update our code
    # print_list(idx+1)
   
print_list(cities,0)
