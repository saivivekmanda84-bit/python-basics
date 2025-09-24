# arithmetic operator
a=10
b=3
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a//b)
print(a%b)
print(a**b)

# comparision operator
x=5
y=6
print(x==y)
print(x!=y)
print(x>y)
print(x<y)
print(x>=y)
print(x<=y)

#  logical operators
#and
p=20
q=30
print(20 and 10)
print(p>5 and q>4)
print(p>20 and q>5)
#or
p=21
q=11
print(p>20 or q>20)
print(p>20 or q>20)
#not
p1=5
q1=0
print(not(p1))
print(not(q1))
print(not(p1>10))

#assignment operator
x1=10
print(x1)
x1+=2
print(x1)
x1-=3
print(x1)
x1*=4
print(x1)
x1/=4
print(x1)
x1//=3
print(x1)
x1**=3
print(x1)
#bitwise operator
a1=5
b1=10
print(a1&b1)
print(a1|b1)
print(~a1)
print(a1^b1)
print(a1<<b1)
print(a1>>b1)
#identity operator
x=[1,2,3,4]
y=x
z=[1,2,3,4]
x=z
print(x is not z)
print(x is z)
print(x is y)
#membership operator
text=[1,2,3]
print(4  in text)#false
print(4 not in text)#true
print(3 in text)#true
print(3 not in text)#false

