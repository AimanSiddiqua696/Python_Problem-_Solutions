# Figure out a way to store 9 and 9.0 as separate value in the set.
# (you can take help of built-in data types)
# collection={9,9.0} returns only nine because 9 and 9.0 have same hash values
# one possible solution using strings
collection={9,"9.0"}
print(collection)
# another possible solution
val={(9,9.0)}
print(val)
# another possible solution using tuples
values={("float",9.0),
        ("int",9)
        }
print(values)