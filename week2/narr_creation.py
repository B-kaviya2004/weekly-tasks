import numpy as np
shape=tuple(map(int,input("Enter rows and columns:").split()))
total=np.prod(shape)
n=list(map(int,input(f"Enter {total} elements:").split()))
arr=np.array(n).reshape(shape)
print(arr)

#boardcasting_vectorization

b=arr+5
print(b)
c=arr-8
print(c)
#d=np.array([5,2,1])
d=np.array([[5,2,1],[4,5,6]])
d=arr*d
print(d)
e=np.array([4,6,9])
#e=np.array([4,6]) #error shapes are different
e=arr/e
print(e)

#using loop
a=[]
arr=np.array([[1,2,3],[4,5,6]])
for i in arr:
    a.append(i*5)
print(a)
