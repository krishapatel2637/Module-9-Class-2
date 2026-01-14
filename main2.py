count=0
list1 = ["Riya","Siya","Arjun","Sid","Kiara","Alia","Shraddha","Abhi","Diya","Priya"]
print(list1)
for i in list1:
    name=i
    if name[0]=='S':
        count=count+1
print(count)