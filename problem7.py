
#What is the 10001 st prime number?
import math
def isPrime(n):
    for i in range(2,int(math.sqrt(n))+1):
        if n%i==0:
            return False
        else:
            pass
    return True
def f(N):   
    compt =0
    i = 2
    m = 0 
    while compt<N:
        if isPrime(i):
            m =i 
            compt+=1
        i+=1

    return {"nombre" :m, compt:"-ème premier"}
