list1 = ["Apple","Mango","Stwawberry","Kiwi","Blueberry","Guava","Watermelon"]
print(f"First element is {list1[0]}")
print(f"Last element is {list1[6]}")
print(f"Last element is {list1[-1]}")
list1.append("Banana")
print(list1)
list1.remove("Apple")
print(list1)
list1.sort()
print(list1)
list1.pop(2)
print(list1)
list1.pop()
print(list1)
list1.reverse()
print(list1)
list1 = list1[:4]
print(list1)
list1 = list1[1:3]
print(list1)
list1 = list1[::2]
print(list1)
list1.clear()
print(list1)