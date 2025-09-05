def isPal(N):
    
    S = str(N)
    L= len(S)
    if L %2 == 0 :
        for i in range(0,L//2):
            if S[i] != S[-(i+1)]:
                return False
    elif L%2 == 1:
        for j in range(0,(L-1)//2):
            if S[j] != S[-(j+1)]:
                return False
    return True


def f():

    #  Find the largest palindrome made from the product of two  3-digit numbers, 
    # basically the largest one is  999*999, lets iterate over the couple (a,b)
    #  begening with (999,999)
    # to find the first one that is a palindrome
    maxp =0

    for a in range (999, 99, -1):
        for b in range(a , 99 , -1):
            p = a*b
            if isPal(p):
                if p >= maxp:
                    maxp = p
                
                    

    return maxp
    
print(f())