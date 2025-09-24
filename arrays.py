#arrays in python:
import array as arr

#creating an array:
# numbers=arr.array('i',[1,2,3,4,5])
# print(type(numbers))
# print(numbers)
# #i=interger
# f= float
# u=string

#accessing arrays elements
# print(numbers[0])
# print(numbers[1])
# print(numbers[2])
# print(numbers[-1])
# print(numbers[-2])

# adding an elements in arrays.
#append()
# numbers.append(7)
# print(numbers)
# #insert()
# numbers.insert(2,6)
# print(numbers)
# #extend():
# numbers.extend([2,6])
# print(numbers)

#deleting an elements:
numbers=arr.array('i',[1,2,3,4,5])
# Remove():
numbers.remove(5)
print(numbers)
# pop():
numbers.pop(2)
print(numbers)

# looping through arrays:
for i in numbers:
        print(i)
#basic operators on arrays:
# len():
# max():
# min():
# sum():