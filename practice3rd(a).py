# WAP to ask the user to enter names of their 3 favorite movies and store them in a list
# this code is written by me
a=input("Enter first favorite movie:")
b=input("Enter second favorite movie:")
c=input("Enter third favorite movie:")
list=[a,b,c]
print("Three favorite movies:",list)
# OR 
# BY USING APPEND
Movies=[]
mov1=input("Enter first favorite movie:")
mov2=input("Enter second favorite movie:")
mov3=input("Enter third favorite movie:")
Movies.append(mov1)
Movies.append(mov2)
Movies.append(mov3)
print(Movies)
# OR ANOTHER METHOD USING APPEND
Movies=[]
mov=input("Enter first favorite movie:")
Movies.append(mov)
mov=input("Enter second favorite movie:")
Movies.append(mov)
mov=input("Enter third favorite movie:")
Movies.append(mov)
print(Movies)
# OR ANOTHER METHOD USING APPEND by not declarainng any variable
Movies=[]
Movies.append(input("Enter first favorite movie:"))
Movies.append(input("Enter second favorite movie:"))
Movies.append(input("Enter third favorite movie:"))
print(Movies)

