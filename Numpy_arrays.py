#importing the numpy library.
import numpy as np
#creating an array with numpy:
# Ad1=np.array([1,2,3,4,5])
# print(Ad1)
#2D array:
# Ad2=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(Ad2)
# [1 2 3]
#  [4 5 6]
#  [7 8 9]]
#methods and operations in numpy arrays:
# 1.basic arrays information methods:
# A=np.array([1,2,3,4,5])
# print(A.ndim)
# Ad2=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(Ad2.ndim)
# #shape():
# Ad2=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(Ad2.shape)
# # size():
# Ad2=np.array([[1,2,3],[4,5,6],])
# print(Ad2.size)
# #dtype
# Ad2=np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(Ad2.dtype)

# 2.creating an arrays with numpy:
#zeros
print(np.zeros(6))
#ones()
print(np.ones(7))
#arrange
print(np.arange(1,11,1))
print(np.arange(0,10,2))
print(np.arange(1,15,2))
# linspace
print(np.linspace(0,1,3))

#mathematical operators():
# a=np.array([1,2,3,4,5])
# print(a+5)#[ 6  7  8  9 10]
# print(a-6)#-5 -4 -3 -2 -1]
# print(a*3)#[ 3  6  9 12 15]
# print(a/2)#[ 3  6  9 12 15]
# print(a//2)#[0 1 1 2 2]
# print(a%2)#[1 0 1 0 1]
# print(a**2)#[ 1  4  9 16 25]
#aggregate function
a=np.array([1,2,3,4,5])
#sum():
print(np.sum(a))
#mean()
print(np.mean(a))
#max()
print(np.max(a))
#min()
print(np.min(a))
# median()
print(np.median(a))
# std():
print(np.std(a))
#cumprod :
print(np.cumprod(a))
#matrix
mat1=np.array([[1,2,3],[4,5,6],[7,8,9]])
mat2=np.array([[9,8,7],[6,5,4],[3,2,1]])
print(mat1+2)
print(mat1**2)
print(mat1*mat2)
#dot
print(np.dot(mat1,mat2))

#Transpose
print(np.transpose(mat1))
print(np.transpose(mat2))

