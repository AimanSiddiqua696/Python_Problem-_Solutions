# *******************
# *******************
# DICTIONARY AND SET
# *******************
# *******************
# ***************
# (I).DICTIONARY
# ***************
info={
    "key":"value", #Using string datatype as a dictionary key
    "name":"Algo Adobe",
    "learning":"coding",
    "age":19,
    "is_adult":True,
    "marks":94.4,
    12:77.6, #Using integer datatype as a dictionary key
    12.45:94.5,#Using float datatype as a dictionary key
    "subjects":["python", "C", "Java"], #list datatype 
    "topics":("dict","set"), #Using tuple datatype as a dictionary key
    True:"Yes", #Using boolean datatype as a dictionary key
    False:"No"

}
print(info)
print(type(info))
# *************************************
# ANOTHER STYLE OF PRINTING DICTIONARY
# *************************************
info={
    "key":"value",
    "name":"Algo Adobe",
    "learning":"coding",
    "age":19,
    "is_adult":True,
    "marks":94.4,
    12:77.6,
    12.45:94.5,
    "subjects":["python", "C", "Java"],
    "topics":("dict","set"),
    True:"Yes",
    False:"No"

}
print(info["key"])
print(info["name"])
print(info["learning"])
print(info["age"])
print(info["is_adult"])
print(info["marks"])
print(info[12])
print(info[12.45])
print(info["subjects"])
print(info["topics"])
print(info[True])
print(info[False])
# ***************************************************
# SEPARATELY EXPLAIN EACH DATATYPE IN DICTIONARY KEY 
# ***************************************************
# ***********************************************
#(1). USING BOOLEAN DATATYPE AS A DICTIONARY KEY
# ***********************************************
my_dic={

    True:"Yes",
    False:"No"
}
print(my_dic[True])
print(my_dic[False])
# *********************************************
#(2). USING TUPLE DATATYPE AS A DICTIONARY KEY
# *********************************************
locations={
    (33.6844, 73.0479):"Islamabad",
    (24.8607, 67.0011):"Karachi"
}
print(locations[(33.6844, 73.0479)])
print(locations[(24.8607, 67.0011)])
# **********************************************
#(3).USING INTEGER DATATYPE AS A DICTIONARY KEY
# **********************************************
int={
    89:"string",
    67:78.8,
    47:78
}
print(int)
# or
print(int[89])
print(int[67])
print(int[47])
# ********************************************
#(4).USING FLOAT DATATYPE AS A DICTIONARY KEY
# ********************************************
flt={
    89.5:"string",
    67.3:88.8,
    67.2:38
}
print(flt)
# or
print(flt[89.5])
print(flt[67.3])
print(flt[67.2])
# *********************************************
#(5).USING STRING DATATYPE AS A DICTIONARY KEY
# *********************************************
str={
    "Country":"France",
    "Capital":"Paris",
    "Village":"Gordes"
}
print(str)
# or
print(str["Country"])
print(str["Capital"])
print(str["Village"])
# ***********************************************************
# IF WE WANT TO ACCESS THE VALUE OF DICTIONARY WITHOUT INDEX 
# ***********************************************************
dict={
    "name":"apnacollege",
    "subjects":["python", "C", "Java"], 
    "topics":("dict","set")
}
print(dict["name"])
print(dict["subjects"])
print(dict["topics"])
# print(dict["surname"])#KeyError: 'surname'(bcz this type of key cannot exist in dict)
# ***************************
# MUTABILITY IF DICTIONARIES
# ***************************
str={
    "Country":"France",
    "Capital":"Paris",
    "Village":"Gordes"
}
str["Country"]="Aiman" #overwrite
str["surname"]="Siddiqua"
print(str["Country"])
print(str["surname"])
print(str)
#******************
# EMPTY DICTIONARY
#******************
null_dic ={}
print(null_dic)
# now we add variables to get dic's keys and values and  insert them in empty dictionary 
null_dic["name"]="Farwa"
null_dic["surname"]="Malik"
print(null_dic["name"])
print(null_dic["surname"])
print(null_dic)
# ******************
# NETSED DICTIONARY 
# ******************
student={
   " name":"Aimansiddiqua",
   "subjects":{
       "phy":97,
       "chem":98,
       "math":95
   }
}
print(student)
print(student["subjects"])
print(student["subjects"]["chem"])
#***********************************
#***********************************
# FUNCTIONS/METHODS IN dictionaries
#***********************************
#***********************************
#*********************************
# (i). dict.keys()_return all keys
#*********************************
code={
   " name":"AimanSiddiqua",
#    nested dictionary's keys are not included
   "subjects":{
       "phy":97,
       "chem":98,
       "math":95
   },
   "age":19,
   }
print(code.keys())
# type cast in list
print(list(code.keys()))
# to check total number of keys/total number of key value pairs
print(len(list(code.keys())))
print(len(code))
#**************************************
# (ii). dict.values()_return all values
#**************************************
word={
    "username":"@gmail.com",
    "password":123456789,
    "students":{
        "name":"hello",
        "surname":"world",
        "gardian":"father"
    },
}
print(word.values())
print(list(word.values()))
#************************************************************
# (iii). dict.items()_return all (key,value) pairs as tuples
#************************************************************
intro={
    "name":"shradha",
    "age":19,
    "students":{
        "name":"hello",
        "surname":"world",
        "gardian":"father"
    },
}
print(intro.items())
# print(list(intro.items()))
list=list(intro.items())
print(list)
print(list[0])#gives first tuple in output
print(list[1])#gives second tuple in output
#***********************************************************************************************************
# (iv). dict.get()_access value of a key in a dictionary without causing an error if the key doesnot exist
#***********************************************************************************************************
intro={
    "name":"Muhammad (PBUH)",
    "age":19,
    "students":{
        "name":"hello",
        "surname":"world",
        "gardian":"father"
    },
}
# simple method
# print(intro["name"])
# by using function
print(intro.get("name1"))
print(intro.get("name"))
# print(intro.get()) #TypeError: get expected at least 1 argument, got 0
print(intro.get("age"))
print(intro.get("students"))
# print(intro["name2"]) #give error
# print(intro.get("name2")) #return 'None' means not error and the next code will also execute
# ***********************************************************************
# (v). dict.update(newDict)_insert the specified items to the dictionary
# ***********************************************************************
pro={
    "Birth Day":"Monday",
    "Birth Date":"6 September",
    "Birth year":2006,
    "Continent":"Asia",
    "Country":"Pakistan",
    "Province":"Punjab",
    "Capital":"Lahore",
    "Division":"Rawalpindi",
    "District":"Attock",
    "Tehsil":"Jand",
    "Village":"Kot Chhajji",
}
pro.update({"name":"AimanSiddiqua"})
print(pro)
# or
newDict={"new":"i am learning programming"}
pro.update(newDict)
print(pro)
# ADDIND MULTIPLE UPDATED KEY VALUE PAIRS
pro.update({"name":"AimanSiddiqua", "surname":"nothing"})
print(pro)
# ANOTHER EXAMPLE
intro={
    "name":"Muhammad (PBUH)",#overwrite by the updated key value pair   
     
    "age":19,
    "students":{
        "name":"hello",
        "surname":"world",
        "gardian":"father"
    },
}
intro.update({"name":"Muhammad(S.A.W)"})
print(intro)
# *********
# (II).SET
# *********
# ADDING INTEGERS/NUMBERS
collection={1,2,3,4} #sets have unique values
print(collection)
print(type(collection))
#ADDING STRINGS
collection1={1,2,3,4,"hello","world","Aiman"} # order not followed
print(collection1)
print(type(collection1))
# ADDING MORE THAN ONE SAME TYPE OF INTEGERS
collection2={1,2,2,2,3,4,4,4,5,5,9,6,7,8,8}
print(collection2)
# ADDING MORE THAN ONE SAME TYPE OF STRINGS
collection3={"hello","world","Aiman","hello","world","Aiman","aiman","siddiqua","Siddiqua"}
print(collection3)
print(type(collection3))
print(len(collection3))
# ADDING DIFFERENT TYPES OF DATATYPES 
collection={1,2,2,2,"hello",4,"world","Pakistan"} #duplicates are  not allowed in sets so,they cannot execute in output
print(collection)
print(len(collection))
print(type(collection))
# **********
# EMPTY SET 
# **********
# EMPTY DICTIONARY SYNTAX
collection={} #empty dictionary
print(type(collection)) #output:<class 'dict'>
# EMPTY SET SYNTAX 
empty_set=set()
print(empty_set)
print(type(empty_set))
# ****************
# METHODS IN SETS
# ****************
# **************************************
# (i). set.add(element)_adds an element
# **************************************
collection=set()
collection.add(1)
collection.add(2)
collection.add(3)
collection.add(4)
collection.add("hello world")
collection.add("Apna college")
collection.add((1,2,3,3)) # we can add more than one time same elements in tuple which are further stored in set 
# collection.add([1,2,3,3]) #TypeError: unhashable type: 'list'
print(len(collection))
print(collection)
# *********************************************
# (ii). set.remove(element)_removes an element
# *********************************************
collection=set()
collection.add(1)
collection.add(2)
collection.add(3)
collection.remove(3)
print(collection)
# ANOTHER WAY OF WRITING CODE 
collection={1,3,4,5}
collection.remove(3)
print(len(collection))
print(collection)
# ***********************************
# (iiI). set.clear()_empties the set
# ***********************************
collection=set()
collection.add(1)
collection.add(2)           
collection.add(3)
collection.clear()
print(collection)
# ANOTHER WAY OF WRITING CODE 
collection={1,3,4,5}
collection.clear()
print(len(collection))
print(collection)
# ****************************************
# (iv)). set.pop()_removes a random value
# ****************************************
collection={"aiman", "siddiqua","algo abode","python","programming","hello world","apna college"}
collection.pop()
print(collection.pop) #<built-in method pop of set object at 0x000002e27ccd1fc0>
print(collection)
print(collection)
# ****************************************************************
# (iv)). set.union(set2)_combines both set values and returns new
# ****************************************************************
set1={1,2,3,4,5}
set2={3,4,5,6,7,8,9,10}
print(set1.union(set2))
# print(set1.union.set2) # AttributeError: 'builtin_function_or_method' object has no attribute 'set2'
# *********************************************************************
# (vi)). set.intersection(set2)_combines common values and returns new
# *********************************************************************
set1={1,2,3,4,5}
set2={3,4,5,6,7,8,9,10}
print(set1.intersection(set2))
print(set1)
print(set2)
# PRACTICE QUESTIONS ARE IN SEPARATE FILES 