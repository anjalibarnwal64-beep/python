friends=["table","chair","5","87238","ranu","anjali"]

print(friends)

friends.append("harry")
print(friends)

l1=[4,6,77,65,78,54]
# l1.sort()
# l1.reverse()
l1.insert(5, 887543998) #insert 887543998 such that its index in the list is 5

l1.sort()
print(l1)
l1.reverse()
print(l1)

print(l1.pop(5))
value=l1.pop(4)
print(value)

print(l1.remove(65))