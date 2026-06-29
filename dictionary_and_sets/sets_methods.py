collection={1,2,4,5,3}
# 1. adding an element
collection.add(7)
print(collection)

# 2. removing an element 
collection.remove(3)
print(collection)

# 3.to empty the set
# collection.clear()
# print(collection)

# 4. removes a random value
collection.pop()
print(collection)#it will return in error if u try it after empty set

# imp methods 
# combine both set values and return new set
set1={1,2,3}
set2={2,3,4,5}
print(set1.union(set2))

# combines common values and returns new set
print(set1.intersection(set2))
