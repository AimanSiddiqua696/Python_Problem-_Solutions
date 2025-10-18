# WRITE A FUNCTION TO PRINT THE ELEMENTS OF A LIST IN A SINGLE LINE.(LIST IS THE PARAMETER )
cities=["islamabad","karachi","quetta","lahore","peshawar","baltistan"]
heroes=["Muhammad(PBUH)","Abu bakr(RA)","Umer(RA)","Usman(RA)","Ali(RA)"]
def print_list(list):
    print(list)
    return list
print_list(cities)
print_list(heroes)
# WE CAN ALSO PRINT IN THE FORM OF THIS STYLE OF CODDING
print(cities[0],end=" ")
print(cities[1],end=" ")
print(cities[2],end=" ")
print(cities[3],end=" ")
print(cities[4],end=" ")

# # WITH USE OF FUNCTION AND LOOP (MORE PROFESSIONAL)
 
cities=["Rawalpindi","Sialkot","Multan","sargodha","Haiderabad","Haripur"]
def print_list(list):
 for item in list:
  print(item, end=" ")
print_list(cities)















# # or
# cities=["islamabad","karachi","quetta","lahore","peshawar","baltistan"]
# heroes=["Muhammad(PBUH)","Abu bakr(RA)","Umer(RA)","Usman(RA)","Ali(RA)"]
# print(heroes[0], end=" ")
# print(heroes[1], end=" ")