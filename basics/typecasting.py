# type conversion(done automatically)
a=5
b=3.5
print(a+b) #float is dominant
# we cant add str and float or int 

# ex 
# a="4" 
# b=4.5
# print(a+b) #error , this is why we use type casting (done manually)

# type casting 
a=int("4")
print(type(a)) #int
b=3.7
print(a+b)
# we cant do this type casting for strings ex: int("mizba") ; itll still be an error

#type casting input
age=int(input("enter your age:"))
print("your age is:",age) #this does not bring much difference but whenever asked to write a proper code can be done in this way