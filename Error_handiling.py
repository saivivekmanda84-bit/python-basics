#types of exception in python:
#1.zeroDivision error:
# try:
#     a=int(input("enter thr numerator"))
#     b=int(input("enter the denominator"))
#     c=a/b
#     print(c)
# except ZeroDivisionError:
#     print("error:division by zero is not possible")


#2.valueError
# try:
#     roll_no=int(input("enter a value: "))
# except ValueError:
#     print("given value is not a integer datatype")

#3.indexError
# try:
#     list=[1,2,34,56,78]
#     print(list[6])
# except IndexError:
#     print("given number  is not found in index")

#4.keyError
# try:
#     dict={
#         "name":"sai",
#         "rollno":"h4",
#     }
#     print(dict["branch"])
# except KeyError:
#     print("given key is not found")

# 5.TypeError
# try:
#     a=int(input("enter a value: "))
#     b=str(input("enter a name: "))
#     print(a+b)
# except TypeError:
#     print("given two datatypes are not added")
    
# NameError
# try:
#     print(mult)
# except NameError:
#     print("variable not declared")
#FileNotFoundError
try:
    file=open("student","r")
    print(file.read())
except FileNotFoundError:
    print("file is not found in system")
finally:
    print("program is excuted")