# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 14:52:39 2025

@author: PrabhuPrasad Tripthy
"""
#Name= Prabhu Prasad Tripathy
#Roll number-2311124

#Question 1
 #summing 1st 20 odd numbers using odd numbers.
sum=0
p=20
x=1
l=[]
n=1
while n<40:
    if x%2!=0:l.append(x)
    x=x+1
    n=n+1
    
print (l)
z=int(len(l))
i=0   
for i in range (z):
    sum=sum+l[i]
    i=i+1
print(sum)
#Factorial of 8
a=0
b=1
for a in range (9):
    if a==0:
        b=1
        a=a+1
    if a>0:
        b=a*b
print(b)

#Question 2
 # For GP series
t=1.25
#e=common ratio
e=0.5
f=[]
f.append(t)
N=1
for N in range (1,15):
    f.append(float(t*e))
    t=t*e
    N=N+1
print(f)
GP=0
g=0
for g in range (int(len(f))):
    GP=GP+f[g]
    g=g+1
print(GP)

# For HP series
t0=1.25
#h= common difference
h=1.5
j=[]
j.append(1/t0)
K=1
for K in range (1,15):
    j.append(float(1/(t0+h)))
    t0=t0+h
    K=K+1
print(j)
HP=0
m=0
for m in range (int(len(j))):
    HP=HP+j[m]
    m=m+1
print(HP)
