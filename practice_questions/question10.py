# wap to check if a list contains a palindrome of elements
# use copy() method
list1=[4,5,3,5,4]
list1_copy=list1.copy()
list1_copy.reverse()

if(list1_copy==list1):
    print("palindrome")
else:
    print("nope")  

list2=[25,26,28]
list2_copy=list2.copy()
list2_copy.reverse()

if(list2_copy==list2):
    print("palindrome")
else:
    print("nope")
        