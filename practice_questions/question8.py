# wap to find the greatest of 3 numbers entered by the user

num1=int(input("enter a:"))
num2=int(input("enter b:"))
num3=int(input("enter c:"))

if(num1>=num2 and num1>=num3):
    print("value a is the greatest")
elif(num2>=num3):
    print("value b is greatest")
else:
    print("value c is greatest")
           

