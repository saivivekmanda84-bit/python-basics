#function:
#syntax
# def function_name(parameters)
#     #function
#     return value #optional
# function_name()
#example
# def greet():
#     print("hello world1")
# greet()
# #calling a function
# def greet():#function name
#     print("hello world1")
# greet()#calling a function
# def greet(name,branch):
#     print("hello world1",name,branch)
# greet("sai","ai&ml")
# greet("sai","ai&ml")
# greet("sai","ai&ml")
# greet("sai","ai&ml")
# #passing paramerters and arguments
# def greet(name,rollno):
#     print("hello",name,"your roll no is",rollno)
# greet("sai","h4")
#types of functions arguments:
#A.positional arguments:
# def greet(name,rollno):
#     print("hello",name,"your roll no is",rollno)
# greet("sai","h4")#hello sai your roll no is h4
#                     #0R
# def greet(rollno,name):
#     print("hello",name,"your roll no is",rollno)
# greet("h4","sai")#hello sai your roll no is h4
# #B)keyword argument:
# def greet(name,rollno):
#     print("hello",name,"your roll no is",rollno)
# greet(name="sai",rollno="h4")#hello sai your roll no is h4


# #default arguments:
# def greet(name="student"):
#     print("hello",name)
# greet()#hello student
# greet("sai naidu")#hello sai naidu
# greet()

# #D)variable-length arguments:
# list1=10,20,30,40,50
# def sum1(*list1):
#     sum2=0
# for i in range(len(list1)):
#     sum2=sum1+list[i]
#     print(sum2)
#     print(type(list1))
#     sum(10,20,30,40,50)
#2.kwargs:
# def details(**info):
#     for i ,j in info.items():
#         print(i,":",j)
# details(name="sai",rollno="h4",branch="csm")

# scope of the variable 
# x=10
# def var1():
#     y=2
# print("inside var1 function",x,y)
# var1()
# def var2():
#     print("inside var2 function",x,y)
# var2()

# print("outside function",x,y)

# #Lambda function:
# def seq(a):
#     print(a*a)
# seq(1000)
# #Lambda function:
# seq=lambda a:a*a
# print(seq(5000))

#factorial
# def factorial(n):
#     fact=1
#     for i in range(n,0,-1):
#         fact=fact*i
#         print(fact)
# factorial(5)
# factorial(4)
#recursive:
def Rfactorial(n):
    if n==0:
        return 1
    else:
        return n* Rfactorial(n-1)
Rfactorial(5)
# def greet():
#     print("hello")
#     return greet()