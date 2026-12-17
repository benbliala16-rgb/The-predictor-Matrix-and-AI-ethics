#the mavkov's matrix :
from numpy import array

def remplir(m,n):
    for i in range(1,n+1):
        for j in range(1,n+1):
            m[i,j] = float(input("give me the "+str(j)+" possibility in " + str(i) + " event : "))
            while(m[i,j]<0 or m[i,j] >1):
                print('repeat')
                m[i,j] = float(input("give me the "+str(j)+" possibility in" + str(i) + " event : "))
   
    print(m)

n= 5#5 events with 5 possibilities
m = array([[float()]*n]*n)
remplir(m,n)
