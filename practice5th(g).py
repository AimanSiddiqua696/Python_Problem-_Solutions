# # PRINT FOR A NUMBER X IN THIS TUPLE USING LOOP
# # (1,4,9,16,25,36,49,64,81,100)
# X=int(input("Enter your number:"))
# tup=(1,4,9,16,25,36,49,64,81,100)
# for el in tup:
#     if(el==X):
#         print("X found")
#         break
#     print(el)
# else:
#     print("THE END")
# #     # ANOTHER WAY OF WRITING CODE 
# tup=(1,4,9,16,25,36,49,64,81,100)
# for el in tup:
#     if(el==49):
#         print("49 found")
#         break
#     print(el)
# else:
#     print("THE END")
    # CODE WRITTEN BY SHARADHA MAM 
tup=(1,4,9,16,25,36,49,64,81,100,49)
x=49
idx=0
for el in tup:
    if(el==x):
        print("Num found at idx",idx)
        break # this break is used to only print the first time coming element 
    idx=idx+1



#     break # if i am writing this then no output will come
#     print(el)
# else:
#     print("THE END")\