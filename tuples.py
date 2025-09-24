#tuples
# example:
# coordinates=("x","y")
# my_num=(1,2,3)
# print(my_num)
# print(type(my_num))

# creating a tuple:
#empty tuple
# emy=()
# # Tuple with number
# N=(1,2,3,4,5,6,7)
# # Tuple with strings:
# S=("a","b","c","d")
# #Tuple with mixed datatypes
# M=(24,3,"a","c",True,"False")
#tuple with single elements:
# a=10
# print(type(a))
# b=[10]
# print(type(b))
# c=(10,20)
# print(type(c))

# Accessing elements:
# a=(20,30,40)
# print(a[0]) #20
# print(a[1]) #30
# print(a[2]) #40
# print(a[-1]) #40
# print(a[-2]) #30
# print(a[-3]) #20

#slicing
# a=(10,20,30,40)
# print(a[0:3]) 
# print(a[1:3])#20,30
# print(a[:3])#10,20,30
# print(a[-3:-1])#20,30

#changing the value:
#tuples are immutable,so cannot change the value.
# a=(10,20,30,40)
# a[1]=50
# print(a) #TypeError: 'tuple' object does not support item assignment
#append().
# a.append(50)
# print(a)

#length():
# print(len(a))
# # max():
# print(max(a))
# # min():
# print(min(a))
# # sum():
# print(sum(a))
#concatination
# a=(10,20,30,40)
# b=(2,3,5,6)
# c=a+b
# print(c)
#repitation
# a=("sai")
# n=int(input("enter the n value: "))
# b=a*n
# print(b)
# searching and checking:
# a=(10,20,30,40,40)
# print(40 in a)
# print(30 not in a)
# #index
# print(a.index(30))
# #count():
# print(a.count(40))
#copying
# a=(10,20,30,40,40)
# b=tuple(a)
# print(b)
# a=(10,20,30,40,40)
# n=int(input("enter A num:",))
# for i in range(0)

#nested tuple():
# t=(10,(20,30),(40,50))
# print(t[1][1])































































































































