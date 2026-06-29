str1='this is str with single quoute,can be problematic while using words w apostrophe'
str2="this is str w double quotes ,majorly used as it doesnt cost much of inconvienience"
str3=''' str with 3 quotes lol'''
print(str1)
print(str2)
print(str3)

# operations performed on string
# 1.concatination
a="Mizba"
b="kowser"
print(a+b) #mizbakowser

# 2.length of str
str="Mizbakowser"
print(len(str))

# 3.to write sentence in different line , we use escape sequence
# \n for new line and \t for tab 

print("hi \n im mizba kowser")

# indexing
str="Mizbakowser"
print(str[0])
#we cant change the data through indexing 

# slicing
str3="Nattala vikas"
print(str3[8:])
# negative indexing 
str4="mizba"
print(str4[:-3])

# string functions 

str7="i am mizba"
print(str7.endswith("ba")) # 1
print(str7.capitalize()) #2
print(str7.replace("am","can be")) #3
print(str7.find("mizba"))#4
print(str7.count("mizba")) #5

