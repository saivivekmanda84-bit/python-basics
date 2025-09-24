#Sets:
#syntax
# my_set={element1,element2,element3}
# unique value:
# a={1,2,3,2,3,1,3,4,4,57,4,57,6,7,4,3,1,8}
# print(a)
#creating a set:
# s1={1,2,3}
# s2={2,12.4,5,"hello"}
# s3=set() #empty set
# print(type(s3))#class set
# print(type(s1))
# print(type(s2))

#accessing
# a={"raniji kanth","snake king","upendra"}
# for role in a:
#     print(role)
    
#adding an element in sets:
# s={12,32,18}
# s.add(25)
# s.update([34,29])
# print(s)

#deleting the elements in sets:
# s={2,3,56,77,74,20,30,3}
# s.remove(3)
# print(s)#2,20,56,74,77,30

#discard():
# s={2,3,56,77,74,20,30,3}
# # s.discard(1)
# # print(s)

# #pop():
# s.pop()
# print(s)

# #clear():
# s.clear()
# print(s)

# mathematical operators in set:
# union:
# a={1,2,3}
# b={4,5,6}
# print(a|b)
# intersection(&):
# a={1,4,2,3}
# b={1,4,5,6}
# print(a&b)

# difference(-)
# a={1,4,2,3}
# b={1,4,5,6}
# print(a-b)#2,3
# print(b-a)#5,6
#symmetric difference(^):
# a={1,4,2,3}
# b={1,4,5,6}
# print(a^b)#1,2,5,6

#mathematical operators using functions:
# a={1,4,2,3}
# b={1,4,5,6}
# # Union
# print(a.union(b))
# # Intersection
# print(a.intersection(b))
# # Difference
# print(a.difference(b))
# # Symmetric difference
# print(a.symmetric_difference(b))

# len():
a={10,49,30,35,68}
print(len(a))
#max():
print(max(a))
#min():
print(min(a))
#sum():
print(sum(a))
a.sort()
print(a)