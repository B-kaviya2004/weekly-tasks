import numpy as np
n,m=list(map(int,input().split()))
r,c=list(map(int,input().split()))
a=[]
b=[]
for i in range(n):
    a.append(list(map(int,input().split())))
for i in range(r):
    b.append(list(map(int,input().split())))
#using loop
result = [[0 for _ in range(len(b[0]))] for _ in range(len(a))]
for i in range(len(a)):
    for j in range(len(b[0])):
        for k in range(len(b)):
            result[i][j] += a[i][k] * b[k][j]
print(result)
#using numpy
x=np.array(a)
y=np.array(b)
#z=x@y or z=np.matmul(x,y) or z=np.dot(x,y)
z=np.dot(x,y)
print(z)