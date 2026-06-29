#nesting
age=int(input("enter your age:")) 
if(age>=18):
    if(age>=65):
        print("cannot drive")
    else:
        print("can drive")
else:
    print("cannot drive")            