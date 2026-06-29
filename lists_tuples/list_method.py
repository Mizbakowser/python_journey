list=[1,6,7]
# methods
list.append(0)
print(list) #1 adds an element

# 2. sorting in ascending
list.sort()
print(list) #itll show none if list is alr sorted

# 3.descending order sort
list.sort(reverse=True)
print(list)

# 4. reversing, only does to original list
list.reverse()
print(list)

# 5.inserting a new element at specific position,first index is written n thn element
list.insert(0,7)
print(list)

# 6.removing most occured element
list1=[1,9,0,3,1,2,4]
list.remove(1)
print(list1)

# 7.removing an element from a specific index
list1.pop(5) #index number is written not element
print(list1)

list1.copy()
print(list1)

