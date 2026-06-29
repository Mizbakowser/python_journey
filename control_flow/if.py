#taking input and using if condition to print 
light=input('light:')
if(light=='red'):
    print('stop')
elif(light=='yellow'):
    print('lookout')
elif(light=='green'):
    print('go')
else:
    print('light is not working')


#marks as input 

marks=int(input("marks:"))
if(marks>=90):
    print("your grade is A")
elif(marks>=80 and marks<90):
    print("your garde is B")
elif(marks>=75 and marks<80):
    print("your grade is C")
else:
    print("youve failed the class")
                                