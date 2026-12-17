#the mavkov's matrix :
from numpy import array

def remplir(m,n):
    for i in range(1,n+1):
        for j in range(1,n+1):
            m[i,j] = float(input("give me the "+str(j)+" possibility in " + str(i) + " event : "))
            while(m[i,j]<0 or m[i,j] >1):
                print('repeat')
                m[i,j] = float(input("give me the "+str(j)+" possibility in" + str(i) + " event : "))

def Mat_Multiplicatin(M,n):
    #this function did not work just with matrix 2×2
    pow = 2
    M[0,0] = power(M[0,0],pow) + (M[0,1])(M[1,0])
    M[0,1] = (M[0,0] )(M[1,0]) + (M[0,1])(M[1,0])
    M[1,0] = (M[0,0])(M[1,0]) + (M[1,0])(M[1,1])
    M[1,1] = (M[0,1])(M[1,0]) + power(M[1,1],pow)
    
def power(a,b):
    
    p=1
    for i in range(b):
        p = p*a
    return p
    
n= 5#5 event and 5 possibilities. 
M= array([[float()]*n]*n)
p = array([[float()]*n]*n)
remplir(M,n)
p  = M
print(p)


