# -*- coding: utf-8 -*-
"""
Created on Thu Aug  7 16:14:51 2025

@author: PrabhuPrasad Tripthy
"""

#Name= Prabhu Prasad Tripathy
#Roll number-2311124

#Question 3
#Reading the matrix
def read_matrix(filename):
    with open(filename, 'r') as f :    
        matrix=[]
        for line in f:
            row= [float(num) for num in line.strip().split()]
            matrix.append(row)
    return matrix

A=read_matrix('asgn0_matA')
B=read_matrix('asgn0_matB')
C=read_matrix('asgn0_vecC')
D=read_matrix('asgn0_vecD')
print(A)
print(B)
print(C)
print(D)

#For Matrix Multiplication

def multmatrix(MAT1,MAT2):
	res=[]
	for i in range(len(MAT1)):
		colsres=[]
		for j in range(len(MAT2[0])):
			colsres.append(0)
		res.append(colsres)
	for k in range(len(MAT1)):
		for l in range(len(MAT2[0])):
			for m in range(len(MAT2)):
				res[k][l]+=MAT1[k][m]*MAT2[m][l]
	return res

# For AB
print("The resultant matrix in AB is", multmatrix(A,B))

#For D.C
# Function to transpose a matrix
def transpose(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    
    
    transposed = []
    for i in range(cols):
        row = []
        for j in range(rows):
            row.append(matrix[j][i])
        transposed.append(row)
    
    return transposed
X=transpose(C)
print(X)

print("The resultant value in D . C is", multmatrix(X,C))

#For BC
print("The resultant matrix in BC is", multmatrix(B,C))






