# wap to enter marks of 3 sub from the userand store thm in a dictionary. start w an empty dictionary& add 1 by 1 . use subject name as key& marks as value

marks={}

x=int(input("enter phy:"))
marks.update({"phy":x})

x=int(input("enter chem:"))
marks.update({"chem":x})

x=int(input("enter math:"))
marks.update({"math":x})

print(marks)