# file=open("student.text","w")
# print("file created")
# file.close()
#types of read
# 1.read()=>
# file=open("student.text","r")
# content=file.read()
# print(content)
# file.close()
# 2.redline()
# file=open("student.text","r")
# content1=file.readline()#1st line
# content2=file.readline()#2nd line
# content3=file.readline()#3rd line
# file.close()

# 3.readline()
# file=open("student.text","r")
# content=file.readline()
# print(content)
# file.close()
#write,writelines
file=open("student.text","a")
file.write("hello c++\n")
file.write("hello sai\n")
file.close()